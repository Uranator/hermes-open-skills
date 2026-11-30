---
name: router-engineer-mega
category: mega
version: 1.0.0
description: Use for network infra OpenWrt sing-box WireGuard VPN mesh.
---

# Router Engineer Mega Skill

**Umbrella skill** for network infrastructure: routing, VPN, proxy stacks, observability, security hardening, and fleet management. Synthesizes OpenWrt mastery, sing-box/mihomo/clash-meta expertise, and carrier-grade practices.

## 🎯 Triggers
- OpenWrt provisioning & configuration
- sing-box / mihomo / clash-meta / v2ray deployment
- WireGuard / Tailscale / Headscale mesh
- BGP / OSPF / static routing design
- DNS architecture (DoH/DoT, authoritative, recursive)
- Traffic engineering & QoS
- Network observability (Prometheus, SNMP, flow)
- Security hardening (nftables, Suricata, Zeek)
- Multi-site VPN mesh
- VPS edge deployment (Reality, URLTest, AEZA SNI)

## 🔄 Workflow

### 1. Infrastructure Assessment
```bash
scripts/inventory.sh --target "$ROUTER_FLEET" --output topology.json
```

### 2. Design Phase
| Task | Tool | Reference |
|------|------|-----------|
| OpenWrt base config | UCI + overlay | `references/openwrt-base.md` |
| sing-box config | JSON + Lua | `references/sing-box-config.md` |
| WireGuard mesh | wg-quick + systemd | `references/wireguard-mesh.md` |
| BGP design | bird2 / frr | `references/bgp-design.md` |
| DNS architecture | Unbound + dnsproxy | `references/dns-architecture.md` |
| Hardening | nftables + fail2ban | `references/hardening.md` |

### 3. Deployment Pipeline
```mermaid
graph LR
    A[Config as Code] --> B[CI Lint + Test]
    B --> C[Staging Deploy]
    C --> D[Integration Tests]
    D --> E[Canary Rollout]
    E --> F[Full Fleet]
    F --> G[Observability Validation]
```

### 4. Operations
- **GitOps**: All config in git, ArgoCD/Flux sync
- **Observability**: Prometheus node-exporter, snmp-exporter, blackbox
- **Alerting**: Latency, packet loss, tunnel state, cert expiry
- **Backup**: Config + certs + keys → encrypted offsite

## 📚 References Structure
```
references/
├── openwrt/
│   ├── base-config.md
│   ├── package-selection.md
│   ├── overlayfs-patterns.md
│   ├── sysupgrade-strategy.md
│   └── custom-feeds.md
├── sing-box/
│   ├── config-schema.md
│   ├── reality-tls.md
│   ├── routing-rules.md
│   ├── dns-config.md
│   └── multi-user.md
├── vpn-mesh/
│   ├── wireguard-topology.md
│   ├── tailscale-derp.md
│   ├── headscale-selfhost.md
│   └── zero-tier-alternative.md
├── routing/
│   ├── bgp-evpn.md
│   ├── ospf-areas.md
│   ├── policy-routing.md
│   └── ecmp-design.md
├── dns/
│   ├── doh-dot.md
│   ├── authoritative.md
│   ├── split-horizon.md
│   └── adblock-lists.md
├── observability/
│   ├── prometheus-exporters.md
│   ├── snmp-mibs.md
│   ├── netflow-sflow.md
│   └── blackbox-probes.md
├── security/
│   ├── nftables-rulesets.md
│   ├── suricata-ids.md
│   ├── zeek-nsm.md
│   └── certificate-management.md
└── company-practices/
    ├── cloudflare-edge.md
    ├── google-b4.md
    ├── meta-express-backbone.md
    └── aws-global-network.md
```

## 📋 Templates Structure
```
templates/
├── openwrt/
│   ├── base.uci
│   ├── firewall.nft
│   ├── network.uci
│   └── dhcp.uci
├── sing-box/
│   ├── client.json
│   ├── server.json
│   ├── relay.json
│   └── dns.json
├── wireguard/
│   ├── peer.conf
│   ├── mesh-topology.yaml
│   └── systemd.service
├── dns/
│   ├── unbound.conf
│   ├── dnsproxy.toml
│   └── blocklists.yaml
├── monitoring/
│   ├── prometheus-rules.yml
│   ├── grafana-dashboards/
│   └── alertmanager.yml
└── deployment/
    ├── ansible-playbook.yml
    ├── flux-kustomization.yaml
    └── argocd-application.yaml
```

## 🤖 Scripts Structure
```
scripts/
├── inventory.sh                   # Fleet discovery + topology
├── openwrt-build.sh               # ImageBuilder custom images
├── sing-box-validate.py           # Config validation + lint
├── wireguard-keygen.sh            # Key rotation + distribution
├── bgp-validate.py                # Route map + policy check
├── dns-test.sh                    # Resolution + latency matrix
├── cert-rotate.sh                 # ACME + manual cert rotation
├── config-drift.sh                # Git vs running config diff
├── failover-test.sh               # Tunnel + path failover
└── bandwidth-shape.sh             # TC/HTB QoS apply
```

## 🏷️ Tags
`networking` `openwrt` `sing-box` `wireguard` `vpn-mesh` `bgp` `dns` `observability` `security-hardening` `gitops`