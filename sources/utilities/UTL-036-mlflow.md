---
id: UTL-036
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://mlflow.org/docs/latest/]
---

# MLflow

## Summary
Open-source platform for ML experiment tracking, model registry, LLM tracing and evaluation, run locally.

## At a Glance

| | |
|---|---|
| Category | Utilities · Experiment tracking and LLM tracing · Domain: Machine learning, AI engineering |
| Priority | High |
| Repository | https://github.com/mlflow/mlflow |
| Documentation | https://mlflow.org/docs/latest/ |
| Related ADRs | ADR-009 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `mlflow` | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `mlflow` | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `mlflow` | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `mlflow` | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `mlflow` | — |

<details>
<summary>Details</summary>

## Key Features
- Experiment tracking
- LLM tracing with automatic instrumentation for 20+ libraries
- Local file or SQLite store

## Limitations
- Anonymous usage data on by default since 3.2.0: set `MLFLOW_DISABLE_TELEMETRY=true`
- Some evaluation features first shipped only in managed Databricks

## Notes
License: Apache-2.0 (Linux Foundation project).
</details>
