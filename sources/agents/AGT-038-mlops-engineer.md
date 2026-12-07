---
id: AGT-038
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/wshobson/agents]
---

# MLOps Engineer (wshobson)

## Summary
Builds ML pipelines with experiment tracking and model registries (MLflow).

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Machine learning |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/machine-learning-ops/agents/mlops-engineer.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents |
| Related ADRs | ADR-009 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: build (ADR-020) |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |
| Claude Code | Native | Documented, not tested: written in the Claude Code agent format (wshobson plugin) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Prompt carried over as `developer_instructions`; tool allowlist not carried over; `model` set by ADR-020 |
| Gemini CLI | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |
| Grok Build | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |

<details>
<summary>Details</summary>

## Key Features
- Experiment tracking with MLflow

## Limitations
- Kubeflow and cloud parts larger than a GPU workstation needs

## Notes
License: MIT. Selective: projects that track experiments.
</details>
