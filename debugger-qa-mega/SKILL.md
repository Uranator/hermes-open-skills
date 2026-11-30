---
name: debugger-qa-mega
category: mega
version: 1.0.0
description: Use for debugging incidents, flaky tests, performance, QA.
---

# Debugger-QA Mega Skill

**Umbrella skill** for systematic debugging, incident response, test strategy, and quality assurance. Combines Google SRE, Netflix Chaos, Meta's debugging culture, and modern observability practices.

## 🎯 Triggers
- Production incident (SEV-1/2/3)
- Flaky test investigation
- Performance regression root cause
- Memory leak / OOM analysis
- Distributed tracing anomalies
- Test strategy & pyramid design
- Release quality gates
- Chaos engineering experiments
- Postmortem facilitation

## 🔄 Workflow

### 1. Incident Classification (≤2 min)
```bash
scripts/triage.sh --auto-classify --source "$ALERT_SOURCE"
# Output: SEV level, suspected domain, on-call escalation
```

### 2. Debugging Methodology
| Symptom Class | Primary Method | Tools | Reference |
|---------------|----------------|-------|-----------|
| Latency spike | RED metrics + traces | Prometheus, Jaeger, eBPF | `references/latency-debug.md` |
| Error rate ↑ | Log correlation + deploy correlation | Loki, GitOps | `references/error-debug.md` |
| OOM/Crash | Heap dump + alloc tracking | pprof, jemalloc, mat | `references/memory-debug.md` |
| Flaky test | Bisection + env diff | git bisect, docker diff | `references/flaky-tests.md` |
| Data corruption | Event sourcing replay | Kafka replay, CDC | `references/data-debug.md` |

### 3. Investigation Loop
```mermaid
graph TD
    A[Alert/Symptom] --> B{Runbook exists?}
    B -->|Yes| C[Execute runbook steps]
    B -->|No| D[Hypothesis generation]
    D --> E[Observability query]
    E --> F{Evidence found?}
    F -->|No| D
    F -->|Yes| G[Root cause isolation]
    G --> H[Mitigation + fix]
    H --> I[Postmortem trigger]
```

### 4. QA Strategy
- **Test Pyramid**: Unit (70%) → Integration (20%) → E2E (10%)
- **Contract Testing**: Every API boundary
- **Property-Based**: Core algorithms
- **Chaos**: Monthly game days
- **Performance**: CI benchmarks + regression detection

## 📚 References Structure
```
references/
├── debugging-methodologies/
│   ├── scientific-method.md
│   ├── differential-diagnosis.md
│   ├── five-whys.md
│   └── fault-tree-analysis.md
├── incident-response/
│   ├── runbook-template.md
│   ├── sev-definitions.md
│   ├── war-room-protocol.md
│   └── communication-templates.md
├── observability/
│   ├── red-metrics.md
│   ├── golden-signals.md
│   ├── distributed-tracing.md
│   ├── logging-best-practices.md
│   └── profiling-production.md
├── testing-strategies/
│   ├── test-pyramid.md
│   ├── contract-testing.md
│   ├── property-based.md
│   ├── mutation-testing.md
│   └── visual-regression.md
├── company-practices/
│   ├── google-sre-workbook.md
│   ├── netflix-chaos-engineering.md
│   ├── meta-debugging-culture.md
│   ├── amazon-operational-excellence.md
│   └── datadog-incident-response.md
└── tools/
    ├── ebpf-tools.md
    ├── pprof-guide.md
    ├── jaeger-query.md
    ├── loki-queries.md
    └── chaos-mesh.md
```

## 📋 Templates Structure
```
templates/
├── runbook-template.md
├── incident-timeline.md
├── postmortem-template.md
├── hypothesis-log.md
├── test-plan-template.md
├── chaos-experiment.md
├── performance-baseline.md
├── flaky-test-investigation.md
└── checklists/
    ├── incident-response.md
    ├── postmortem-quality.md
    ├── release-qa.md
    └── chaos-game-day.md
```

## 🤖 Scripts Structure
```
scripts/
├── triage.sh                      # Auto-classify + enrich alert
├── collect-evidence.sh            # Logs, traces, metrics, deploys
├── correlate-deploy.sh            # GitOps deploy correlation
├── bisect-flaky.sh                # Git bisect for flaky tests
├── memory-analyzer.py             # Heap dump analysis
├── trace-analyzer.py              # Span analysis + critical path
├── benchmark-ci.sh                # Performance regression detection
├── chaos-runner.sh                # Chaos experiment executor
└── postmortem-generator.sh        # From timeline + evidence
```

## 🏷️ Tags
`debugging` `incident-response` `qa` `testing` `observability` `chaos-engineering` `postmortems` `sre`