# Subscription Pipeline Pattern (Python + GitHub Actions)

## Overview
Automated pipeline for fetching VLESS/Reality configs from public sources, testing latency via TCP handshake, filtering, and publishing filtered subscription for Tachyon router.

## Pipeline Stages

### 1. Fetch Sources
- **igareck**: `https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/main/BLACK_VLESS_RUS.txt` (base64-encoded lines)
- **kort0881**: `https://raw.githubusercontent.com/kort0881/vpn-vless-configs-russia/main/configs.txt` (may 404)
- Use `requests.get()` with 30s timeout
- Decode base64 or parse plain text lines
- Filter for `vless://` URLs only

### 2. Parse VLESS URLs
- Parse `vless://uuid@server:port?params#name` format
- Extract: uuid, server, port, flow, tls, sni, reality params (pbk, sid), fingerprint, type, path, host
- Use `urllib.parse.urlparse()` and `parse_qs()`
- Skip invalid/unparseable entries

### 3. TCP Handshake Latency Test
- **Method**: Async TCP connect to `server:port` (not full VLESS handshake)
- **Timeout**: 1000ms (configurable)
- **Concurrency**: 20 parallel connections (semaphore)
- **Metric**: Round-trip time in milliseconds
- **Why TCP only**: Fast, no crypto overhead, good proxy for actual latency

### 4. Filter & Select
- **Exclude**: VPS IP (PLACEHOLDER_TARGET_IP) — VPS is configured separately on router
- **Keep**: Nodes with ping < 1000ms and ping != None
- **Sort priority**:
  1. Preferred range (100-400ms) first
  2. Then by ascending latency
- **Limit**: Top 30 nodes

### 5. Output Format
- **File**: `generated/mix.txt` (base64-encoded)
- **Content**: One vless:// URL per line, re-encoded from parsed objects
- **Also save**: `generated/mix_plain.txt` for debugging

## GitHub Actions Workflow
```yaml
# .github/workflows/update-subscriptions.yml
name: Update Subscriptions
on:
  schedule:
    - cron: "0 * * * *"  # Every hour
  workflow_dispatch:

jobs:
  collect:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
          submodules: recursive
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: "pip"
      - name: Install dependencies
        working-directory: ./sub-builder/config-sub-platform
        run: pip install -r requirements.txt
      - name: Run subscription pipeline
        working-directory: ./sub-builder/config-sub-platform
        run: python main.py
      - name: Copy generated files to main repo
        run: |
          mkdir -p generated
          cp -r sub-builder/config-sub-platform/generated/* generated/ 2>/dev/null || true
      - name: Commit and push generated files
        run: |
          git config user.name "github-actions"
          git config user.email "actions@github.com"
          git add generated/
          git diff --staged --quiet || git commit -m "chore: update subscriptions [skip ci]"
          git push
```

## Python Implementation Template
```python
import asyncio
import base64
import urllib.parse
import requests
import socket

SOURCES = [
    {"name": "igareck", "url": "https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/main/BLACK_VLESS_RUS.txt"},
    {"name": "kort0881", "url": "https://raw.githubusercontent.com/kort0881/vpn-vless-configs-russia/main/configs.txt"},
]

VPS_EXCLUDE_IP = "PLACEHOLDER_TARGET_IP"
MAX_NODES = 30
PING_TIMEOUT_MS = 1000
PREFERRED_RANGE = (100, 400)
CONCURRENT = 20

async def test_tcp(host, port, timeout_ms):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout_ms / 1000.0)
    try:
        start = time.perf_counter()
        await asyncio.get_event_loop().sock_connect(sock, (host, port))
        return int((time.perf_counter() - start) * 1000)
    except:
        return None
    finally:
        sock.close()

# Full implementation in sub-builder/config-sub-platform/main.py
```

## Tachyon Subscription Config
```bash
# On router
 uci set tachyon.@subscription[0].url='https://raw.githubusercontent.PLACEHOLDER_YOUR_PRIVATE_KEY.txt'
 uci set tachyon.@subscription[0].interval='6h'
 uci commit tachyon
```

## Cron on Router
```bash
echo "0 */6 * * * /usr/bin/tachyon subscription_update_if_due" >> /etc/crontabs/root
/etc/init.d/cron restart
```

## Key Parameters
| Parameter | Value | Rationale |
|-----------|-------|-----------|
| TCP timeout | 1000ms | Filters high-latency nodes, keeps responsive ones |
| Preferred range | 100-400ms | Optimal for video streaming, gaming |
| Max nodes | 30 | Balance diversity vs. config size |
| Concurrency | 20 | Fast testing without overwhelming sources |
| Update frequency | Hourly (GitHub) / 6h (router) | Fresh nodes, not too aggressive |
| VPS exclusion | Yes | VPS configured separately as fallback |

## Common Pitfalls
- **Base64 decode fails on non-ASCII**: Ensure input is valid base64 before decoding
- **Source URL 404**: Handle gracefully, continue with other sources
- **All nodes timeout**: Increase timeout or check network connectivity
- **GitHub Actions TLS timeout**: Use longer timeout or retry logic
- **Raw.githubusercontent.com blocked**: Consider ghproxy.net mirror in workflow