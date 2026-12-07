---
id: MDL-002
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# gpt-oss-20b

## Summary
OpenAI's open-weight reasoning model, mixture of experts with 21B parameters and 3.6B active, built for tool use and agentic tasks.

## At a Glance

| | |
|---|---|
| Category | Models · Local open-weight · Domain: Cross-cutting |
| Priority | High |
| Repository | https://huggingface.co/openai/gpt-oss-20b (Ollama: `gpt-oss:20b`) |
| Documentation | https://openai.com/index/introducing-gpt-oss |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `ollama launch opencode` (Ollama `docs/integrations/opencode.mdx`) | Through UTL-018; also hosted on Groq (MDL-004) |
| Claude Code | Fully Compatible | Documented, not tested: `ollama launch claude`, Ollama's Anthropic-compatible API (`docs/integrations/claude-code.mdx`) | Through UTL-018; also hosted on Groq (MDL-004) |
| Codex CLI | Fully Compatible | Documented, not tested: `ollama launch codex` (`docs/integrations/codex.mdx`) | Through UTL-018; also hosted on Groq (MDL-004) |
| Gemini CLI | Unsupported | No route documented: Ollama lists no Gemini CLI integration and PLT-004 describes Gemini models only | Use Gemini API (MDL-006) |
| Grok Build | Unsupported | No route documented in the sources consulted (Ollama lists no Cursor integration) | — |

<details>
<summary>Details</summary>

## Key Features
- 21B total, 3.6B active parameters
- Runs within 16 GB of memory (MXFP4, model card)
- Adjustable reasoning effort

## Limitations
- a GPU workstation: fits; runs mostly on the CPU
- a light laptop: does not fit locally; use MDL-004 instead

## Notes
License: Apache-2.0 with a usage policy.
</details>
