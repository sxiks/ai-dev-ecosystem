---
id: AGT-039
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/wshobson/agents]
---

# DevOps Troubleshooter (wshobson)

## Summary
Diagnoses failing builds, containers, CI pipelines and services from logs.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/distributed-debugging/agents/devops-troubleshooter.md` (reviewed at `e66c24f`) |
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
- Log analysis and container debugging

## Limitations
- Kubernetes parts only when a cluster exists

## Notes
License: MIT.
</details>
