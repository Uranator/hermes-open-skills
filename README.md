# hermes-open-skills

Коллекция скиллов для автоматизации OpenWrt и Git-воркфлоу с помощью Hermes AI

## Навыки (Skills)

| Скилл | Описание |
|-------|----------|
| `router-openwrt-master` | Полный цикл управления OpenWrt: прошивка, базовый конфиг, пакеты, бэкапы |
| `router-singbox-stack` | Proxy-стек: sing-box 1.12 / mihomo / clash-meta / v2ray / xray — установка, конфиг, health-check |
| `router-vpn-mesh` | Mesh-сеть роутеров: WireGuard, Tailscale, Headscale, ZeroTier — настройка и мониторинг |
| `router-security-hardening` | Защита роутеров: nftables аудит, IDS/IPS (Suricata/Zeek/Snort), fail2ban, hardening |
| `router-observability` | Метрики, логи, алерты, дашборды для парка роутеров: Prometheus, Grafana, Loki, Alertmanager |
| `router-config-sync` | Синхронизация конфигов роутеров между Vault, Git и OpenWrt устройствами |
| `openwrt-singbox-config` | Configure sing-box on OpenWrt via UCI with Tachyon/VPNpool outbound, routing rules |
| `router-tachyon-config` | Tachyon VPN на OpenWrt: UCI outbound, routing, Git, cron |
| `infra-router-openwrt-singbox-infra` | Deploy OpenWrt + sing-box VPS: Reality, URLTest, AEZA SNI |
| `subscription-pipeline-management` | Manage VPN subscription pipeline from sources to routers |
| `github-actions-automation` | Manage GitHub Actions CI/CD workflows для router-autoconfig |
| `git-workflow` | Git workflow enforcement: Conventional Commits, no secrets, защита веток, хуки |

## Установка

```bash
# Клонирование
git clone https://github.com/uranator/hermes-open-skills.git

# Установка в Hermes (пример)
cp -r skills/* ~/.hermes/skills/
```

## Лицензия

MIT License — см. [LICENSE](LICENSE)

## Вклад

См. [CONTRIBUTING.md](CONTRIBUTING.md)