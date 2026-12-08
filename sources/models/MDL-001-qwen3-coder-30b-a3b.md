---
id: MDL-001
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# Qwen3-Coder 30B-A3B Instruct

## Summary
Open-weight coding model, mixture of experts with 30.5B parameters and 3.3B active, 256K context, built for agentic coding and tool use.

## At a Glance

| | |
|---|---|
| Category | Models · Local open-weight · Domain: Cross-cutting |
| Priority | High |
| Repository | https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct (Ollama: `qwen3-coder:30b`) |
| Documentation | https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Related ADRs | ADR-006 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `ollama launch opencode` (Ollama `docs/integrations/opencode.mdx`) | Through UTL-018 |
| Claude Code | Fully Compatible | Documented, not tested: `ollama launch claude`, Ollama's Anthropic-compatible API (`docs/integrations/claude-code.mdx`) | Through UTL-018 |
| Codex CLI | Fully Compatible | Documented, not tested: `ollama launch codex` (`docs/integrations/codex.mdx`) | Through UTL-018 |
| Gemini CLI | Unsupported | No route documented: Ollama lists no Gemini CLI integration and PLT-004 describes Gemini models only | Use Gemini API (MDL-006) |
| Grok Build | Unsupported | No route documented in the sources consulted (Ollama lists no Cursor integration) | — |

<details>
<summary>Details</summary>

## Key Features
- 30.5B total, 3.3B active parameters (model card)
- About 19 GB at Q4_K_M (Ollama library, third-party summary)
- Tool calling

## Limitations
- GPU workstation: fits in RAM; runs mostly on the CPU, so expect modest speed
- Light laptop: does not fit
- The model card warns of memory errors at 256K context and suggests 32K
- Not tested in the 2026-12-07 round: it is a mixture-of-experts model like MDL-002, whose GPU offload failed through Vulkan on an AMD Polaris card, and CPU-only it needs about 19 GB plus the context, too tight next to a desktop session on about 32 GB of RAM

## Notes
License: Apache-2.0.
</details>
