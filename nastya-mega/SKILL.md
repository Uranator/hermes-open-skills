---
name: nastya-mega
category: mega
version: 1.0.0
description: Use for Nastya ops CRM automation comms knowledge bases.
---

# Nastya Mega Skill

**Umbrella skill** for Nastya's operational universe: CRM pipeline management, automation & project management, communications & calendar mastery, and knowledge base architecture. Unifies all Nastya-* skills into a single operational command center.

## 🎯 Triggers
- Lead management & deal progression
- Automation scenarios & zaps
- Project & ticket orchestration
- Inbox zero & communication templates
- Calendar optimization & scheduling
- Knowledge base structure & sync
- Formula & schema management
- Cross-system data enrichment

## 🔄 Workflow

### 1. Daily Operations
```bash
scripts/daily-ops.sh --mode morning --output briefing.md
```

### 2. Domain Integration
| Domain | Core Skill | Reference |
|--------|------------|-----------|
| CRM Pipeline | nastya-crm-pipeline | `references/crm-pipeline.md` |
| Automation/PM | nastya-automation-pm | `references/automation-pm.md` |
| Comms/Calendar | nastya-comms-scheduling | `references/comms-scheduling.md` |
| Knowledge Bases | nastya-knowledge-bases | `references/knowledge-bases.md` |

### 3. Unified Pipeline
```mermaid
graph LR
    A[Lead Capture] --> B[Enrichment + Score]
    B --> C[Deal Stage + Owner]
    C --> D[Automation Triggers]
    D --> E[Comms Sequence]
    E --> F[Calendar Booking]
    F --> G[Knowledge Capture]
    G --> H[Report + Iterate]
```

### 4. Quality Gates
- **CRM**: 0 stale deals >14 days, 100% next-action defined
- **Automation**: 99%+ success rate, <5 min debugging
- **Comms**: Inbox <10, response <4h business, templates 80%+
- **Knowledge**: Auto-tagged, linked, searchable, synced

## 📚 References Structure
```
references/
├── crm-pipeline/
│   ├── stages-definition.md
│   ├── lead-scoring.md
│   ├── enrichment-sources.md
│   ├── deal-velocity.md
│   └── forecasting.md
├── automation-pm/
│   ├── zap-patterns.md
│   ├── scenario-library.md
│   ├── ticket-workflows.md
│   ├── project-templates.md
│   └── webhook-architecture.md
├── comms-scheduling/
│   ├── inbox-zero.md
│   ├── template-library.md
│   ├── calendar-blocks.md
│   ├── scheduling-links.md
│   └── follow-up-system.md
├── knowledge-bases/
│   ├── schema-design.md
│   ├── formula-library.md
│   ├── relation-patterns.md
│   ├── sync-rules.md
│   └── automation-rules.md
└── integration/
    ├── cross-system-ids.md
    ├── data-contracts.md
    ├── error-handling.md
    └── monitoring.md
```

## 📋 Templates Structure
```
templates/
├── daily-briefing.md
├── weekly-review.md
├── monthly-planning.md
├── quarterly-strategy.md
├── crm/
│   ├── deal-template.md
│   ├── lead-scorecard.md
│   └── forecast-model.xlsx
├── automation/
│   ├── zap-template.yaml
│   ├── scenario-spec.md
│   └── ticket-template.md
├── comms/
│   ├── email-templates/
│   ├── calendar-templates/
│   └── follow-up-sequences/
└── knowledge/
    ├── note-templates/
    ├── schema-definitions.yaml
    └── sync-config.yaml
```

## 🤖 Scripts Structure
```
scripts/
├── daily-ops.sh                   # Morning briefing + evening wrap
├── crm-health.py                  # Stale deals + next actions
├── automation-monitor.py          # Zap/scenario success rates
├── inbox-processor.py             # Template matching + triage
├── calendar-optimizer.py          # Conflict + buffer + focus
├── knowledge-sync.sh              # Cross-system sync + verify
├── enrichment-engine.py           # Multi-source lead enrich
├── forecast-generator.py          # Pipeline + probability
├── weekly-report.py               # KPIs + trends + actions
└── quarterly-review.py            # Strategic + tactical
```

## 🏷️ Tags
`nastya` `crm` `automation` `project-management` `communications` `scheduling` `knowledge-bases` `operations` `integration`