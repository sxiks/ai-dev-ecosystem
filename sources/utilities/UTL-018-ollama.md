---
id: UTL-018
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# Ollama

## Summary
Local model runner with an OpenAI-compatible and an Anthropic-compatible API, a model library and launch commands for coding agents.

## At a Glance

| | |
|---|---|
| Category | Utilities · Local inference · Domain: AI engineering; Cross-cutting |
| Priority | High |
| Repository | https://github.com/ollama/ollama (reviewed at `ce94980`) |
| Documentation | https://github.com/ollama/ollama/tree/main/docs |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `ollama launch opencode` (Ollama `docs/integrations/opencode.mdx`) | Local models |
| Claude Code | Fully Compatible | Documented, not tested: `ollama launch claude`, Ollama's Anthropic-compatible API (`docs/integrations/claude-code.mdx`) | Local models |
| Codex CLI | Fully Compatible | Documented, not tested: `ollama launch codex` (`docs/integrations/codex.mdx`) | Local models |
| Gemini CLI | Unsupported | No route documented: Ollama lists no Gemini CLI integration and PLT-004 describes Gemini models only | Use Gemini API (MDL-006) |
| Grok Build | Unsupported | No route documented in the sources consulted (Ollama lists no Cursor integration) | — |

<details>
<summary>Details</summary>

## Key Features
- `ollama launch claude`, `opencode`, `codex`
- Vulkan backend for AMD and Intel GPUs without ROCm support (`docs/gpu.mdx`)
- Model library (`ollama pull`)

## Limitations
- The Polaris (RX 400/500) is not in the ROCm list; it runs through Vulkan
- For AMD GPUs the `ollama` user may need the `render` group

## Related Resources
MDL-001, MDL-002, MDL-003, UTL-019, UTL-020.

## Notes
License: MIT. Runs a GPU workstation's local models (ADR-006).
</details>
