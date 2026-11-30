---
name: design-mega-mega
category: mega
version: 1.0.0
description: Use for UI/UX design, design systems, motion, accessibility.
---

# Design Mega-Mega Skill

**Umbrella skill** for product design, design systems, motion/3D, accessibility, and design-to-production workflows. Synthesizes practices from Figma, Airbnb DLS, Shopify Polaris, Vercel Geist, Linear, Stripe, and leading design engineering teams.

## 🎯 Triggers
- Product design (discovery → hi-fi → prototype)
- Design system architecture & token management
- Figma → Code automation
- Motion design & scroll-telling
- 3D/WebGL/Shader integration
- Accessibility audits (WCAG 2.2)
- Core Web Vitals optimization
- Design-to-production handoff
- Design quality gates in CI

## 🔄 Workflow

### 1. Design Process
```bash
scripts/design-process.sh --phase discovery --output brief.md
```

### 2. Domain Playbooks
| Domain | Framework | Reference |
|--------|-----------|-----------|
| Product Design | Double Diamond + Jobs-to-be-Done | `references/product-design.md` |
| Design System | Tokens → Components → Docs | `references/design-system.md` |
| Figma Automation | Variables + Tokens + Plugins | `references/figma-automation.md` |
| Motion/3D | FLIP + WebGL + GSAP | `references/motion-3d.md` |
| Accessibility | WCAG 2.2 + Inclusive Design | `references/accessibility.md` |
| Design-to-Prod | Visual Tests + Storybook | `references/design-to-production.md` |

### 3. Production Pipeline
```mermaid
graph LR
    A[Research + JTBD] --> B[Low-fi + Flows]
    B --> C[Hi-fi + Prototypes]
    C --> D[Design System Tokens]
    D --> E[Component Implementation]
    E --> F[Visual Regression Tests]
    F --> G[Accessibility Audit]
    G --> H[Ship + Measure]
```

### 4. Quality Gates
- **Tokens**: Single source of truth (Figma + code sync)
- **Components**: 100% Storybook coverage, a11y tested
- **Motion**: 60fps, prefers-reduced-motion respected
- **A11y**: WCAG 2.2 AA, axe-core zero violations
- **Performance**: CLS <0.1, LCP <2.5s, INP <200ms

## 📚 References Structure
```
references/
├── product-design/
│   ├── double-diamond.md
│   ├── jobs-to-be-done.md
│   ├── design-sprints.md
│   ├── user-research.md
│   └── prototyping-fidelity.md
├── design-system/
│   ├── token-architecture.md
│   ├── component-lifecycle.md
│   ├── theming-strategy.md
│   ├── versioning.md
│   └── adoption-metrics.md
├── figma-automation/
│   ├── variables-tokens.md
│   ├── plugin-development.md
│   ├── rest-api.md
│   ├── dev-mode.md
│   └── ci-integration.md
├── motion-3d/
│   ├── flip-technique.md
│   ├── webgl-shaders.md
│   ├── gsap-patterns.md
│   ├── scroll-telling.md
│   └── performance-budget.md
├── accessibility/
│   ├── wcag-22-checklist.md
│   ├── inclusive-design.md
│   ├── screen-reader-testing.md
│   ├── color-contrast.md
│   └── keyboard-navigation.md
├── design-to-production/
│   ├── visual-regression.md
│   ├── storybook-workflows.md
│   ├── chromatic-ci.md
│   ├── figma-devmode.md
│   └── handoff-checklist.md
└── company-practices/
    ├── figma-dls.md
    ├── airbnb-dls.md
    ├── shopify-polaris.md
    ├── vercel-geist.md
    ├── linear-design.md
    ├── stripe-elements.md
    └── notion-design-system.md
```

## 📋 Templates Structure
```
templates/
├── design-brief.md
├── token-spec.md
├── component-spec.md
├── motion-spec.md
├── accessibility-audit.md
├── visual-regression-config.md
├── design-sprint-plan.md
├── handoff-checklist.md
├── figma/
│   ├── token-file.fig.json
│   ├── component-library.fig
│   └── motion-presets.fig
└── code/
    ├── tokens/
    ├── components/
    ├── hooks/
    └── storybook/
```

## 🤖 Scripts Structure
```
scripts/
├── design-process.sh              # Phase gate automation
├── token-sync.sh                  # Figma ↔ Code (Style Dictionary)
├── component-scaffold.sh          # From spec → React/Vue/Svelte
├── visual-regression.sh           # Chromatic/Playwright/Storybook
├── accessibility-audit.sh         # axe-core + manual checks
├── performance-budget.sh          # Bundle + CWV enforcement
├── figma-export.py                # Assets + specs via API
├── design-token-validate.py       # Contrast + naming + completeness
└── motion-profile.py              # FPS + reduced-motion verify
```

## 🏷️ Tags
`design` `design-system` `figma` `motion` `3d` `accessibility` `design-to-production` `visual-regression` `tokens`