---
name: vault-curator-mega
category: mega
version: 1.0.0
description: Use for knowledge bases Obsidian Zettelkasten MOCs tagging.
---

# Vault Curator Mega Skill

**Umbrella skill** for knowledge architecture: vault organization, Zettelkasten methodology, graph-based knowledge, automated classification, MOC (Maps of Content) creation, and curation workflows. Synthesizes Obsidian mastery, Roam Research patterns, Notion databases, and academic PKM (Personal Knowledge Management) practices.

## 🎯 Triggers
- Vault restructuring & architecture
- Zettelkasten / atomic notes implementation
- Knowledge graph construction & querying
- MOC (Map of Content) creation & maintenance
- Automated tagging, NER, topic modeling
- Deduplication & content merging
- Cross-vault synchronization
- Knowledge base search & retrieval
- Digital garden / public knowledge publishing

## 🔄 Workflow

### 1. Architecture Assessment
```bash
scripts/vault-audit.sh --path "$VAULT_PATH" --output architecture-report.md
```

### 2. Methodology Selection
| Goal | Approach | Reference |
|------|----------|-----------|
| Personal PKM | Zettelkasten + MOCs | `references/zettelkasten.md` |
| Team Knowledge | Graph + MOCs + Templates | `references/team-knowledge.md` |
| Research Archive | Literature notes + Concept notes | `references/research-archive.md` |
| Digital Garden | Publish-ready + Quartz | `references/digital-garden.md` |
| Enterprise Wiki | Classification + Governance | `references/enterprise-wiki.md` |

### 3. Curation Pipeline
```mermaid
graph LR
    A[Capture (Fleeting)] --> B[Process (Literature)]
    B --> C[Distill (Permanent)]
    C --> D[Connect (Links + Tags)]
    D --> E[MOC Integration]
    E --> F[Review Schedule]
    F --> G[Publish/Archive]
```

### 4. Quality Standards
- **Atomicity**: One idea per note
- **Connectivity**: ≥3 links per permanent note
- **Tagging**: Controlled vocabulary + auto-tags
- **MOC Coverage**: Every domain has a map
- **Review Cycle**: Quarterly for active, annually for archive

## 📚 References Structure
```
references/
├── methodologies/
│   ├── zettelkasten.md
│   ├── evergreen-notes.md
│   ├── johnny-decimal.md
│   ├── paragon-method.md
│   └── cornell-notes.md
├── architecture/
│   ├── vault-structure.md
│   ├── folder-vs-tag.md
│   ├── moc-patterns.md
│   ├── hub-note-patterns.md
│   └── transclusion-strategies.md
├── automation/
│   ├── auto-tagging.md
│   ├── ner-extraction.md
│   ├── topic-modeling.md
│   ├── deduplication.md
│   ├── link-suggestion.md
│   └── sync-strategies.md
├── tools/
│   ├── obsidian-plugins.md
│   ├── dataview-queries.md
│   ├── canvas-workflows.md
│   ├── graph-analysis.md
│   └── quartz-publishing.md
├── company-practices/
│   ├── roam-research-patterns.md
│   ├── notion-databases.md
│   ├── github-wiki-patterns.md
│   ├── gitbook-structure.md
│   └── docusaurus-knowledge.md
└── governance/
    ├── naming-conventions.md
    ├── review-cadence.md
    ├── deprecation-policy.md
    └── access-control.md
```

## 📋 Templates Structure
```
templates/
├── fleeting-note.md
├── literature-note.md
├── permanent-note.md
├── moc-template.md
├── hub-note.md
├── project-note.md
├── meeting-note.md
├── person-note.md
├── concept-note.md
├── source-note.md
├── tag-taxonomy.yaml
├── dataview-dashboards/
│   ├── inbox.md
│   ├── moc-index.md
│   ├── review-queue.md
│   └── orphan-notes.md
└── publishing/
    ├── quartz-config.yml
    ├── digital-garden-theme/
    └── seo-frontmatter.md
```

## 🤖 Scripts Structure
```
scripts/
├── vault-audit.sh                 # Structure + health + metrics
├── auto-tag.py                    # NER + LLM tagging
├── deduplicate.py                 # Semantic similarity + merge
├── moc-generator.py               # From graph clusters
├── link-suggester.py              # Co-citation + embedding
├── sync-vaults.sh                 # Multi-vault + remote
├── publish-garden.sh              # Quartz build + deploy
├── dataview-optimizer.py          # Query performance
├── broken-links.sh                # Find + fix
└── review-scheduler.py            # Spaced repetition queue
```

## 🏷️ Tags
`knowledge-management` `obsidian` `zettelkasten` `moc` `knowledge-graph` `auto-tagging` `deduplication` `digital-garden` `pkm`