---
id: UTL-019
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# llama.cpp

## Summary
C/C++ inference engine for GGUF models with CPU, Vulkan, ROCm, CUDA and other backends; Ollama builds on it.

## At a Glance

| | |
|---|---|
| Category | Utilities · Local inference · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/ggml-org/llama.cpp (reviewed at `45b8962`) |
| Documentation | https://github.com/ggml-org/llama.cpp/tree/master/docs |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference: used through Ollama | — |
| Claude Code | Not Verified | Reference: used through Ollama | — |
| Codex CLI | Not Verified | Reference: used through Ollama | — |
| Gemini CLI | Not Verified | Reference: used through Ollama | — |
| Grok Build | Not Verified | Reference: used through Ollama | — |

<details>
<summary>Details</summary>

## Key Features
- Vulkan backend
- `llama-server` with an OpenAI-compatible API

## Limitations
- Manual model and server management

## Notes
License: MIT. Reference: Ollama (UTL-018) covers its use.
</details>
