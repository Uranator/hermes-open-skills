# Tachyon Routing Reference

Tachyon is a high-performance transparent proxy for OpenWrt (Russian-developed, successor to ndm/xtables-addons). This reference covers routing configuration patterns discovered during production optimization.

## 🔑 Core Concepts

### Sections & Priority
- Sections define routing rules with `action` (bypass/connection/proxy) and `priority` (lower = higher priority)
- Direct_RU (priority 1) catches RF traffic first
- VPN_Proxy (priority 10) catches specific non-RF lists
- **match_all='1'** on a section = catch-all for everything not matched above

### Community Lists (Pre-built, in `/etc/tachyon/rulesets/*.trs`)
| List | Covers | Use Case |
|------|--------|----------|
| `ru_whitelist` | Russian domains/IPs | Direct_RU bypass |
| `ru_domains` | .ru/.su zones | Direct_RU bypass |
| `telegram` | Telegram domains | VPN_Proxy |
| `youtube` | YouTube/Googlevideo | VPN_Proxy |
| `geoblock` | Geo-blocked services | VPN_Proxy |
| `meta` | Instagram/Facebook/WhatsApp | VPN_Proxy |
| `google_ai` | Google AI services | VPN_Proxy |
| `games_all` | Discord, Steam, Epic, etc. | VPN_Proxy |
| `ai_all` | OpenRouter, Anthropic, etc. | VPN_Proxy |
| `microsoft` | GitHub, Azure, Office | VPN_Proxy (via proxy_vpn_2) |
| `google_services` | Google APIs — **leaks to Direct if present** |
| `vps_clouds` | Cloud provider endpoints | VPN_Proxy |
| `docker`, `github`, `gitlab_notion`, `jetbrains`, `figma_adobe` | Dev tools | VPN_Proxy |

**Always use existing lists** — never create custom domain lists. The `.trs` rulesets are compiled and optimized.

## ⚙️ Configuration Patterns

### 1. RF Direct, Everything Else VPN
```bash
# Direct_RU (priority 1) - RF traffic
tachyon.Direct_RU.action='bypass'
tachyon.Direct_RU.priority='1'
tachyon.Direct_RU.community_lists='ru_whitelist' 'ru_domains' 'push' 'captive_ntp_stun' 'zoom_teams' 'apple' 'smart_cars'

# VPN_Proxy (priority 10) - specific non-RF lists
tachyon.VPN_Proxy.action='connection'
tachyon.VPN_Proxy.priority='10'
tachyon.VPN_Proxy.community_lists='telegram' 'youtube' 'ai_all' 'geoblock' 'meta' 'google_ai' 'games_all' 'microsoft' 'github' 'docker' 'gitlab_notion' 'jetbrains' 'figma_adobe' 'vps_clouds' 'docker' 'cloudfront' 'fastly' 'doh_dot_dns'

# Catch-all via match_all (NOT default_fallback)
tachyon.VPN_Proxy.match_all='1'
```

### 2. Critical: default_fallback Does NOT Work
- UCI: `tachyon.settings.default_fallback='proxy'` is **ignored by tachyon-core**
- Route explain shows `default_fallback:none` even when set
- **Use `match_all='1'` on the VPN section instead**

### 3. Duplicate Sections Exist
- Check for `direct_ru_ot_taykona` or similar auto-generated duplicates
- They may contain `google_services` which leaks Google to Direct
- **Always grep for `google_services` across all sections**:
```bash
uci show tachyon | grep -i google_services
```

## 🛠️ Diagnostic Commands

```bash
# Route decision for a domain
tachyon route_explain PLACEHOLDER_TARGET_IP/24 discord.com 443 tcp

# List all community lists in use
uci show tachyon | grep community_list

# List available rulesets
ls /etc/tachyon/rulesets/*.trs

# Health check (fixes DNS bootstrap)
tachyon doctor --fix

# Reload config (faster than restart)
tachyon reload

# Full restart
tachyon restart
```

## 🐛 Common Pitfalls

| Pitfall | Symptom | Fix |
|---------|---------|-----|
| `default_fallback` set but ignored | Non-listed domains go Direct | Use `match_all='1'` on VPN section |
| `google_services` in duplicate Direct section | Google.com goes Direct | `uci del_list tachyon.<dup_section>.community_lists='google_services'` |
| Custom domain list created | `Invalid service in community lists` | Use existing `.trs` lists only |
| Desync sections left enabled | High RAM/CPU, 4K buffering | Delete all `Desync_*` sections |
| VPN section quarantined | Telegram goes Direct | Remove invalid `community_lists` entries |

## 📋 Optimization Checklist

1. **Remove all Desync sections** (YouTube, Telegram, Torrents, Web) → saves ~30-50 MB RAM
2. **Set `match_all='1'` on VPN_Proxy** → catch-all for non-RF traffic
3. **Purge `google_services` from ALL Direct sections**
4. **Add relevant lists to VPN_Proxy**: `meta` (Instagram), `games_all` (Discord), `ai_all` (OpenRouter), `microsoft` (GitHub)
5. **Run `tachyon doctor --fix`** after changes
6. **Verify with `route_explain`** for: ya.ru, discord.com, instagram.com, google.com, telegram.org, openrouter.com, reddit.com, youtube.com

## 💡 Performance Notes
- Free RAM after Desync removal: **95 MB+** (was ~92 MB)
- `tachyon reload` applies UCI changes without full restart
- FakeIP DNS mode used for proxied traffic (127.0.0.42:53)
- TProxy mark: `0x04000000` for intercepted connections
- Balancer: `urltest` with `generate_204` checks every 60s

## 🔗 Related Files
- `/etc/tachyon/rulesets/` — community list rulesets (.trs)
- `/usr/share/tachyon-core/cache.db` — DNS/subscription cache
- UCI config: `uci show tachyon`

---
*Updated from production optimization session: Denis LE (Cudy WR3000S v1, OpenWrt 24.10.5, Tachyon 1.8.7)