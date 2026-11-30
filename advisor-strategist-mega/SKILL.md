---
name: advisor-strategist-mega
category: mega
version: 1.0.0
description: Use for strategy, vision, roadmaps, market analysis.
---

# Advisor-Strategist Mega Skill

**Umbrella skill** for strategic advisory: vision setting, metric definition, roadmap building, market analysis, decision frameworks, and executive communication. Synthesizes McKinsey/BCG methodologies, a16z/Sequoia venture frameworks, and tech strategy from Amazon, Google, Meta, Netflix.

## 🎯 Triggers
- Vision & mission definition
- North Star metric & OKR design
- Strategic roadmap (quarterly/annual)
- Market entry / product strategy
- Competitive positioning
- Resource allocation & portfolio management
- Organizational design for strategy
- Board / investor communication
- M&A / partnership evaluation

## 🔄 Workflow

### 1. Strategic Context
```bash
scripts/strategy-context.sh --org "$ORG" --horizon 3y --output context.md
```

### 2. Framework Selection
| Question | Framework | Reference |
|----------|-----------|-----------|
| Where to play? | Where-to-Play/How-to-Win | `references/play-to-win.md` |
| What to build? | Jobs-to-be-Done + Wardley | `references/portfolio.md` |
| How to measure? | North Star + OKR trees | `references/metrics.md` |
| When to pivot? | Discovery-driven planning | `references/pivot.md` |
| How to organize? | Team Topologies + Inverse Conway | `references/org-design.md` |

### 3. Strategy Loop
```mermaid
graph LR
    A[Environment Scan] --> B[Strategic Options]
    B --> C[Option Evaluation]
    C --> D[Commit + Resource]
    D --> E[Execute + Measure]
    E --> F[Learn + Adapt]
    F --> A
```

### 4. Decision Quality
- **Pre-mortem**: Every major decision
- **Red Team**: Assigned challenger
- **Bayesian Updating**: Explicit priors + evidence
- **Decision Journal**: Rationale + confidence + review date
- **Kill Criteria**: Pre-defined exit conditions

## 📚 References Structure
```
references/
├── frameworks/
│   ├── play-to-win.md
│   ├── wardley-mapping.md
│   ├── jobs-to-be-done.md
│   ├── north-star-metric.md
│   ├── okr-trees.md
│   ├── discovery-driven.md
│   ├── real-options.md
│   └── pre-mortem.md
├── strategy-types/
│   ├── product-strategy.md
│   ├── platform-strategy.md
│   ├── go-to-market.md
│   ├── pricing-strategy.md
│   ├── international.md
│   └── m-and-a.md
├── decision-quality/
│   ├── bayesian-updating.md
│   ├── red-teaming.md
│   ├── decision-journal.md
│   ├── kill-criteria.md
│   └── disagreement-commit.md
├── communication/
│   ├── executive-memo.md
│   ├── board-deck.md
│   ├── strategy-narrative.md
│   └── one-pager.md
├── company-practices/
│   ├── amazon-pr-faq.md
│   ├── google-okrs.md
│   ├── meta-ruthless-prioritization.md
│   ├── netflix-culture-deck.md
│   ├── a16z-market-framework.md
│   ├── sequoia-business-plan.md
│   ├── stripe-written-culture.md
│   └── shopify-t-shaped.md
└── org-design/
    ├── team-topologies.md
    ├── inverse-conway.md
    ├── decision-rights.md
    └── API-mandate.md
```

## 📋 Templates Structure
```
templates/
├── strategy-one-pager.md
├── vision-mission.md
├── north-star-definition.md
├── okr-tree.md
├── roadmap-quarterly.md
├── roadmap-annual.md
├── strategic-options.md
├── decision-record.md
├── pre-mortem.md
├── red-team-report.md
├── executive-memo.md
├── board-deck.md
├── portfolio-map.md
└── org-design.md
```

## 🤖 Scripts Structure
```
scripts/
├── strategy-context.sh            # Env scan + internal data
├── option-generator.py            # From frameworks + data
├── okr-cascade.py                 # Top-down + bottom-up
├── roadmap-synthesizer.py         # Dependencies + capacity
├── decision-journal.py            # Log + review reminders
├── pre-mortem-facilitator.py      # Structured workshop
├── bayesian-updater.py            # Priors + evidence → posterior
├── kill-criteria-tracker.py       # Automated monitoring
└── strategy-review.py             # Quarterly retrospective
```

## 🏷️ Tags
`strategy` `advisory` `vision` `metrics` `roadmap` `decision-making` `okr` `wardley` `competitive` `org-design`