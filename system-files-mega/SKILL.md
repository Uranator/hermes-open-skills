---
name: system-files-mega
category: mega
version: 1.0.0
description: Use for filesystem, disk, backup, sync, permissions.
---

# System Files Mega Skill

**Umbrella skill** for filesystem mastery: disk analysis, cleanup, backup, synchronization, permissions, macOS/Linux maintenance, and storage optimization. Combines *nix sysadmin practices, macOS specifics, and modern tooling (ncdu, duf, rclone, borg, restic).

## 🎯 Triggers
- Disk space analysis & reclamation
- Automated cleanup (caches, logs, temp, duplicates)
- Backup strategy & implementation
- File synchronization (local, cloud, cross-device)
- Permission auditing & hardening
- macOS system maintenance
- Linux filesystem tuning (ext4, xfs, btrfs, zfs)
- Large file / directory management
- Forensic file analysis

## 🔄 Workflow

### 1. System Assessment
```bash
scripts/sys-audit.sh --scope full --output system-report.md
```

### 2. Domain Playbooks
| Task | Tool Stack | Reference |
|------|------------|-----------|
| Disk Analysis | ncdu, duf, dust, baobab | `references/disk-analysis.md` |
| Cleanup | fdupes, rmlint, bleachbit | `references/cleanup.md` |
| Backup | borg, restic, rclone, rsync | `references/backup.md` |
| Sync | rclone, syncthing, unison | `references/sync.md` |
| Permissions | ACL, capabilities, sudoers | `references/permissions.md` |
| macOS Maintenance | tmutil, mdutil, periodic | `references/macos-maintenance.md` |

### 3. Operations Pipeline
```mermaid
graph LR
    A[Inventory + Baseline] --> B[Policy Definition]
    B --> C[Automation Rules]
    C --> D[Scheduled Execution]
    D --> E[Verification + Alerts]
    E --> F[Report + Iterate]
```

### 4. Safety Rules
- **Dry-run first**: Every destructive op has `--dry-run`
- **Backup before delete**: Snapshots / Trash / Versioned
- **Allowlist over blocklist**: Explicit keep patterns
- **Audit trail**: Every op logged with timestamp + user
- **Rollback**: One-command restore for last 30 days

## 📚 References Structure
```
references/
├── disk-analysis/
│   ├── tools-comparison.md
│   ├── visualization.md
│   ├── large-file-hunting.md
│   └── directory-profiling.md
├── cleanup/
│   ├── cache-directories.md
│   ├── log-rotation.md
│   ├── duplicate-detection.md
│   ├── temp-file-management.md
│   └── package-manager-caches.md
├── backup/
│   ├── borg-patterns.md
│   ├── restic-patterns.md
│   ├── rclone-remotes.md
│   ├── snapshot-strategies.md
│   ├── encryption.md
│   └── restore-testing.md
├── sync/
│   ├── rclone-config.md
│   ├── syncthing-topology.md
│   ├── unison-profiles.md
│   ├── conflict-resolution.md
│   └── bandwidth-throttling.md
├── permissions/
│   ├── posix-acls.md
│   ├── capabilities.md
│   ├── sudoers-patterns.md
│   ├── macos-tcc.md
│   └── audit-framework.md
├── macos/
│   ├── time-machine.md
│   ├── spotlight-reindex.md
│   ├── syslog-management.md
│   ├── launchd-services.md
│   └── homebrew-maintenance.md
└── linux/
    ├── filesystem-choice.md
    ├── lvm-management.md
    ├── btrfs-snapshots.md
    ├── zfs-pools.md
    └── iotop-analysis.md
```

## 📋 Templates Structure
```
templates/
├── backup-policy.yaml
├── cleanup-rules.yaml
├── sync-profile.yaml
├── permission-baseline.yaml
├── maintenance-schedule.yaml
├── disk-quota-policy.yaml
├── forensic-checklist.md
├── restore-runbook.md
└── monitoring/
    ├── prometheus-rules.yml
    ├── grafana-dashboard.json
    └── alert-rules.yml
```

## 🤖 Scripts Structure
```
scripts/
├── sys-audit.sh                   # Full system inventory
├── disk-analyze.sh                # ncdu + duf + custom
├── cleanup-run.sh                 # Rule-based + dry-run
├── backup-run.sh                  # Borg/Restic + verify
├── sync-run.sh                    # Rclone/Syncthing + verify
├── permission-audit.sh            # Baseline + drift
├── macos-maintenance.sh           # tmutil + mdutil + brew
├── duplicate-find.sh              # fdupes + rmlint + review
├── large-files.sh                 # Find + classify + action
└── restore-test.sh                # Automated restore verification
```

## 🏷️ Tags
`filesystem` `disk-analysis` `cleanup` `backup` `sync` `permissions` `macos` `linux` `maintenance` `automation`