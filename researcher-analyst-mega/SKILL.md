---
name: researcher-analyst-mega
category: mega
version: 1.0.0
description: Use for deep research, competitive intel, market analysis.
---

# Researcher-Analyst Mega Skill

**Umbrella skill** for systematic research, competitive intelligence, market analysis, and data-driven insight generation. Combines academic rigor, OSINT techniques, and analyst frameworks from McKinsey, Gartner, Forrester, and top tech research teams.

## 🎯 Triggers
- Deep technical research (papers, patents, source code)
- Competitive intelligence (traffic, keywords, backlinks, pricing)
- Market sizing & TAM/SAM/SOM
- Technology landscaping & trend mapping
- Academic literature review
- Data analysis & visualization
- Due diligence (technical/commercial)
- Strategic option evaluation

## 🔄 Workflow

### 1. Research Protocol Definition
```bash
scripts/init-research.sh --topic "$TOPIC" --depth deep --output protocol.md
```

### 2. Methodology Selection
| Research Type | Primary Method | Reference |
|---------------|----------------|-----------|
| Technical deep-dive | Systematic literature review | `references/literature-review.md` |
| Competitive analysis | Multi-source triangulation | `references/competitive-intel.md` |
| Market sizing | Bottom-up + top-down | `references/market-sizing.md` |
| Technology mapping | Wardley + hype cycle | `references/tech-landscaping.md` |
| Due diligence | Data room + expert calls | `references/due-diligence.md` |

### 3. Execution Loop
```mermaid
graph LR
    A[Research Question] --> B[Source Identification]
    B --> C[Collection + Extraction]
    C --> D[Synthesis + Coding]
    D --> E[Insight Generation]
    E --> F[Validation + Peer Review]
    F --> G[Deliverable Production]
```

### 4. Quality Standards
- **Source Hierarchy**: Primary > Secondary > Tertiary
- **Triangulation**: Minimum 3 independent sources per claim
- **Recency**: ≤12 months for tech, ≤24 for strategy
- **Bias Mitigation**: Devil's advocate, pre-mortem, red team
- **Reproducibility**: Full audit trail, scripts, raw data

## 📚 References Structure
```
references/
├── methodologies/
│   ├── systematic-review.md
│   ├── competitive-intelligence.md
│   ├── market-sizing.md
│   ├── technology-landscaping.md
│   ├── due-diligence.md
│   └── expert-elicitation.md
├── frameworks/
│   ├── porters-five-forces.md
│   ├── pestle.md
│   ├── swot-toes.md
│   ├── wardley-mapping.md
│   ├── gartner-hype-cycle.md
│   └── mckinsey-3-horizons.md
├── sources/
│   ├── academic-databases.md
│   ├── patent-search.md
│   ├── sec-filings.md
│   ├── traffic-estimation.md
│   ├── keyword-intelligence.md
│   ├── backlink-analysis.md
│   ├── app-store-intel.md
│   └── github-analytics.md
├── company-practices/
│   ├── google-research.md
│   ├── microsoft-research.md
│   ├── meta-reality-labs.md
│   ├── a16z-market-research.md
│   └── sequoia-market-maps.md
├── tools/
│   ├── semantic-scholar-api.md
│   ├── lens-patents.md
│   ├── similarweb-api.md
│   ├── ahrefs-api.md
│   ├── crunchbase-api.md
│   └── pitchbook-api.md
└── bias-mitigation/
    ├── confirmation-bias.md
    ├── availability-bias.md
    ├── survivor-bias.md
    └── pre-mortem-technique.md
```

## 📋 Templates Structure
```
templates/
├── research-protocol.md
├── literature-review-matrix.md
├── competitive-battlecard.md
├── market-sizing-model.xlsx
├── technology-radar.md
├── due-diligence-checklist.md
├── expert-interview-guide.md
├── synthesis-framework.md
├── deliverables/
│   ├── executive-memo.md
│   ├── deep-dive-report.md
│   ├── battlecard-onepager.md
│   └── decision-appendix.md
└── checklists/
    ├── source-quality.md
    ├── triangulation.md
    ├── bias-review.md
    └── reproducibility.md
```

## 🤖 Scripts Structure
```
scripts/
├── init-research.sh               # Scaffold project structure
├── collect-sources.py             # API + scraping orchestration
├── extract-entities.py            # NER + topic modeling
├── synthesize-findings.py         # Cross-source synthesis
├── generate-battlecard.sh         # Competitive one-pager
├── market-model.py                # TAM/SAM/SOM calculator
├── tech-radar-update.py           # Positioning visualization
├── citation-manager.py            # BibTeX + Zotero sync
└── reproducibility-audit.sh       # Full pipeline verification
```

## 🏷️ Tags
`research` `competitive-intelligence` `market-analysis` `literature-review` `due-diligence` `osint` `data-analysis` `decision-support`