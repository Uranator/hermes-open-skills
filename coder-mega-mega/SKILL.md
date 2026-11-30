---
name: coder-mega-mega
category: mega
version: 1.0.0
description: Use for writing, reviewing, refactoring production code.
---

# Coder Mega-Mega Skill

**Umbrella skill** for production-grade code: writing, reviewing, refactoring, testing, and shipping. Synthesizes practices from Google, Meta, Netflix, Stripe, Shopify, and elite open-source projects.

## 🎯 Triggers
- Feature implementation (greenfield or brownfield)
- Code review (author or reviewer)
- Refactoring & technical debt paydown
- Performance optimization
- Language/framework migration
- CI/CD pipeline improvements
- Developer experience (DX) tooling
- Onboarding new team members

## 🔄 Workflow

### 1. Task Classification
```bash
# Classify the work type
scripts/classify-task.sh --input "$TASK_DESCRIPTION"
# Output: feature|bugfix|refactor|perf|migration|tooling
```

### 2. Standards Selection
| Language | Style Guide | Linter/Formatter | Reference |
|----------|-------------|------------------|-----------|
| Go | Google/Effective Go | golangci-lint + gofmt | `references/go-style.md` |
| Rust | Rust API Guidelines | clippy + rustfmt | `references/rust-style.md` |
| TypeScript | Google TS Style | eslint + prettier | `references/ts-style.md` |
| Python | Google Python Style | ruff + black | `references/python-style.md` |
| Multi | Universal | biome/oxlint | `references/polyglot.md` |

### 3. Implementation Loop
```mermaid
graph LR
    A[Spec/ADR] --> B[Scaffold from template]
    B --> C[Write tests first (TDD)]
    C --> D[Implement minimal viable]
    D --> E[Run quality gates]
    E --> F{Pass?}
    F -->|No| D
    F -->|Yes| G[Self-review checklist]
    G --> H[Create PR + reviewers]
```

### 4. Quality Gates (Non-negotiable)
- **Tests**: Unit ≥80%, Integration ≥60%, Contract 100%
- **Static Analysis**: Zero critical/high findings
- **Complexity**: Cyclomatic <10, Cognitive <15
- **Dependencies**: No vulnerable, no unused, license check
- **Documentation**: Public APIs 100%, ADRs for decisions

### 5. Review Checklist
- [ ] `templates/code-review-checklist.md`
- [ ] Security: `templates/security-review.md`
- [ ] Performance: `templates/perf-checklist.md`
- [ ] Observability: `templates/observability-checklist.md`

## 📚 References Structure
```
references/
├── language-guides/
│   ├── go-style.md
│   ├── rust-style.md
│   ├── typescript-style.md
│   ├── python-style.md
│   └── polyglot-patterns.md
├── company-practices/
│   ├── google-code-review.md
│   ├── meta-phabricator-flow.md
│   ├── netflix-freedom-responsibility.md
│   ├── stripe-api-consistency.md
│   ├── shopify-rails-patterns.md
│   └── vercel-edge-patterns.md
├── patterns/
│   ├── clean-architecture.md
│   ├── domain-driven-design.md
│   ├── hexagonal-architecture.md
│   ├── event-sourcing.md
│   └── cqrs.md
├── testing/
│   ├── testing-pyramid.md
│   ├── property-based-testing.md
│   ├── contract-testing.md
│   └── chaos-testing.md
├── performance/
│   ├── profiling-guide.md
│   ├── allocation-patterns.md
│   ├── cache-strategies.md
│   └── database-optimization.md
├── dx-tooling/
│   ├── ide-setup.md
│   ├── git-hooks.md
│   ├── pre-commit-config.md
│   └── local-dev-env.md
└── infrastructure/
    └── subscription-pipeline.md  # VPN subscription fetch/filter/publish pipeline
```

## 📋 Templates Structure
```
templates/
├── code-review-checklist.md
├── security-review.md
├── perf-checklist.md
├── observability-checklist.md
├── pr-template.md
├── issue-template.md
├── rfcs/
│   ├── feature-rfc.md
│   ├── refactor-rfc.md
│   └── migration-rfc.md
├── scaffolding/
│   ├── go-service/
│   ├── rust-cli/
│   ├── ts-api/
│   └── python-ml/
└── checklists/
    ├── pre-commit.md
    ├── pre-merge.md
    └── release-readiness.md
```

## 🤖 Scripts Structure
```
scripts/
├── classify-task.sh
├── scaffold-service.sh          # From template + language
├── run-quality-gates.sh         # All lints, tests, scans
├── generate-mocks.sh            # From interfaces
├── dependency-audit.sh          # Vulns, licenses, unused
├── complexity-report.py         # Cyclomatic/cognitive
├── test-coverage-report.py      # Per-package breakdown
└── pr-size-analyzer.sh          # Enforces small PRs
```

## 🏷️ Tags
`coding` `code-review` `tdd` `refactoring` `quality-gates` `multi-language` `dx` `standards`