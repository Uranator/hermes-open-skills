---
name: architect-cto-mega
category: mega
version: 1.0.0
description: Use for architecture, tech strategy, CTO leadership.
---

# Architect-CTO Mega Skill

**Umbrella skill** aggregating architectural excellence, technology strategy, and CTO-level decision-making from FAANG+, unicorns, and high-scale startups.

## 🎯 Triggers
- System architecture design & review
- Technology stack selection & migration
- Scaling decisions (10K → 10M+ users)
- Technical debt assessment & paydown strategy
- Team topology & org structure for engineering
- Build vs buy decisions
- Platform engineering strategy
- Security & compliance architecture

## 🔄 Workflow

### 1. Context Gathering (5-10 min)
```bash
# Run context collector
scripts/collect-context.sh --domain architecture --scale current
```

### 2. Decision Framework Selection
| Situation | Framework | Reference |
|-----------|-----------|-----------|
| New system design | RFC + ADR | `references/adr-template.md` |
| Tech stack choice | Weighted scoring | `references/tech-radar.md` |
| Scaling bottleneck | Theory of Constraints | `references/scaling-playbook.md` |
| Re-org | Team Topologies | `references/team-topologies.md` |
| Build vs Buy | Wardley Mapping | `references/wardley-maps.md` |

### 3. Analysis & Synthesis
- Apply relevant framework(s) from references/
- Cross-reference with company-specific patterns in `references/company-patterns/`
- Document trade-offs in ADR format

### 4. Decision Output
- **ADR** (Architecture Decision Record) → `templates/adr-template.md`
- **Tech Radar** update → `templates/tech-radar.md`
- **Migration Plan** (if applicable) → `templates/migration-plan.md`
- **Risk Register** → `templates/risk-register.md`

### 5. Communication
- Executive summary (1-pager) → `templates/exec-summary.md`
- Team presentation deck → `templates/arch-review-deck.md`

## 📚 References Structure
```
references/
├── adr-template.md              # Standard ADR format
├── tech-radar.md                # Thoughtworks-style radar
├── scaling-playbook.md          # Patterns from Google/Amazon/Meta
├── team-topologies.md           # Skelton & Pais patterns
├── wardley-maps.md              # Strategic mapping
├── company-patterns/            # Per-company deep dives
│   ├── google-sre.md
│   ├── amazon-api-mandate.md
│   ├── meta-monorepo.md
│   ├── netflix-chaos.md
│   ├── stripe-api-design.md
│   └── shopify-modular-monolith.md
├── architecture-principles.md   # Universal principles
├── decision-frameworks.md       # When to use which
└── anti-patterns.md             # Common failures
```

## 📋 Templates Structure
```
templates/
├── adr-template.md              # Fill-in ADR
├── tech-radar.md                # Quadrant-based assessment
├── migration-plan.md            # Phased migration with rollback
├── risk-register.md             # Risk × Impact matrix
├── exec-summary.md              # 1-page for leadership
├── arch-review-deck.md          # 10-slide review template
├── rfcs/                        # RFC templates
│   ├── new-service.md
│   ├── database-migration.md
│   └── platform-adoption.md
└── checklists/
    ├── pre-design-review.md
    ├── post-mortem.md
    └── security-review.md
```

## 🤖 Scripts Structure
```
scripts/
├── collect-context.sh           # Gathers repo, infra, team context
├── generate-adr.sh              # Scaffolds ADR from template
├── tech-radar-update.py         # Updates radar from decisions
├── dependency-graph.py          # Maps service dependencies
├── scaling-simulator.py         # Load test projection
└── architecture-lint.sh         # Checks ADR compliance
```

## 🏷️ Tags
`architecture` `cto` `strategy` `scaling` `decision-making` `adrs` `tech-radar` `team-topologies`