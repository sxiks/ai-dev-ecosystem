---
id: UTL-020
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# llmfit

## Summary
Detects CPU, RAM and GPU and recommends which open models fit the machine.

## At a Glance

| | |
|---|---|
| Category | Utilities · Model sizing · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/AlexsJones/llmfit (reviewed at `9eb544e`) |
| Documentation | https://github.com/AlexsJones/llmfit#readme |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform | — |

<details>
<summary>Details</summary>

## Key Features
- Fit report per model and quantization
- Bundled agent skill

## Limitations
- Detects AMD GPUs through `rocm-smi`: on the Polaris (RX 400/500) the GPU memory must be given by hand

## Notes
License: MIT. Selective: with the GPU memory set by hand on a GPU workstation.
</details>
