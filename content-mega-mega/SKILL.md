---
name: content-mega-mega
category: mega
version: 1.0.0
description: Use for content strategy, SEO, social video, growth, copy.
---

# Content Mega-Mega Skill

**Umbrella skill** for end-to-end content operations: strategy, creation, optimization, distribution, and measurement across SEO, editorial, social video, growth experimentation, and conversion copywriting. Synthesizes practices from HubSpot, Ahrefs, Morning Brew, MrBeast, top SaaS blogs, and creator economy leaders.

## 🎯 Triggers
- Content strategy & calendar planning
- SEO cluster development & technical optimization
- Editorial production workflow
- Short-form video (Reels/TikTok/Shorts)
- Growth experimentation (A/B, viral loops)
- Conversion copy (landing pages, email sequences)
- Content repurposing & distribution
- Performance analytics & reporting

## 🔄 Workflow

### 1. Strategy & Planning
```bash
scripts/content-strategy.sh --quarter Q1 --goals "$OKRS" --output calendar.md
```

### 2. Channel-Specific Playbooks
| Channel | Core Framework | Reference |
|---------|----------------|-----------|
| SEO/Editorial | Topic clusters + E-E-A-T | `references/seo-editorial.md` |
| Technical SEO | Crawl/index/render/CWV | `references/seo-technical.md` |
| Social Video | Hook-Retain-Reward loop | `references/social-video.md` |
| Growth | Funnel + experimentation | `references/growth-experimentation.md` |
| Conversion Copy | PAS/AIDA + CRO | `references/copy-conversion.md` |
| Operations | Calendar + approvals + AI | `references/content-ops.md` |

### 3. Production Pipeline
```mermaid
graph LR
    A[Ideation + Keyword Research] --> B[Brief + Outline]
    B --> C[Draft + Expert Review]
    C --> D[Optimize (SEO/Video/CRO)]
    D --> E[Approval Workflow]
    E --> F[Publish + Distribute]
    F --> G[Measure + Iterate]
```

### 4. Quality Gates
- **SEO**: Target keyword in H1, 3+ clusters, CWV green
- **Video**: Hook <3s, retention >50% at 30s, CTA clear
- **Copy**: Framework compliant, readability <8th grade, A/B ready
- **Ops**: Calendar 4 weeks ahead, approvals <24h, assets versioned

## 📚 References Structure
```
references/
├── seo-editorial/
│   ├── topic-clusters.md
│   ├── eeat-framework.md
│   ├── content-briefs.md
│   ├── nlp-optimization.md
│   └── content-refresh.md
├── seo-technical/
│   ├── crawl-budget.md
│   ├── indexation-strategy.md
│   ├── schema-markup.md
│   ├── core-web-vitals.md
│   └── site-audit.md
├── social-video/
│   ├── hook-formulas.md
│   ├── retention-tactics.md
│   ├── trend-jacking.md
│   ├── repurposing-matrix.md
│   └── platform-algorithms.md
├── growth-experimentation/
│   ├── funnel-metrics.md
│   ├── ab-testing.md
│   ├── viral-coefficient.md
│   ├── retention-cohorts.md
│   └── north-star-metric.md
├── copy-conversion/
│   ├── frameworks.md
│   ├── landing-pages.md
│   ├── email-sequences.md
│   ├── ab-test-copy.md
│   └── psychological-triggers.md
├── content-ops/
│   ├── editorial-calendar.md
│   ├── approval-workflows.md
│   ├── ai-assistance.md
│   ├── asset-management.md
│   └── team-structure.md
└── company-practices/
    ├── hubspot-content-engine.md
    ├── ahrefs-blog.md
    ├── morning-brew-newsletter.md
    ├── mrbeast-youtube.md
    ├── notion-seo.md
    └── vercel-dx-content.md
```

## 📋 Templates Structure
```
templates/
├── content-brief.md
├── seo-cluster-map.md
├── video-script.md
├── ab-test-hypothesis.md
├── landing-page-wireframe.md
├── email-sequence-map.md
├── editorial-calendar.xlsx
├── content-audit-scorecard.md
├── repurposing-checklist.md
└── deliverables/
    ├── blog-post.md
    ├── video-package/
    ├── landing-page/
    └── newsletter-issue.md
```

## 🤖 Scripts Structure
```
scripts/
├── content-strategy.sh            # Quarter planning from OKRs
├── keyword-research.py            # Cluster + intent + difficulty
├── content-audit.py               # Inventory + gap analysis
├── video-hook-generator.py        # From proven formulas
├── ab-test-calculator.py          # Sample size + duration
├── repurposing-engine.py          # 1 asset → 10 formats
├── performance-dashboard.py       # GA4 + GSC + social APIs
├── content-calendar-sync.sh       # Notion/Asana/GCal sync
├── seo-technical-audit.sh         # Crawl + CWV + schema
```

## 🏷️ Tags
`content` `seo` `editorial` `social-video` `growth` `conversion-copy` `content-ops` `repurposing` `analytics`