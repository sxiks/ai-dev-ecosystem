---
id: MDL-002
kind: component
research_status: reviewed
decision: adopted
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
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5, Ollama 0.40.21): OpenCode 2 discovered the local Ollama models without configuration (`ollama/<model>`); a CPU-only variant (`num_gpu 0`, `num_ctx 16384`) searched the repository with the grep tool and answered correctly in 4 min 15 s (8.8 tokens a second). GPU runs through Vulkan failed on an AMD Polaris card (see Limitations) | Through UTL-018; also hosted on Groq (MDL-004) |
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
- GPU workstation: fits; runs mostly on the CPU
- **Vulkan on AMD Polaris (8 GB), Ollama 0.40.21, test of 2026-12-07:** every GPU offload failed: full offload produced repeated tokens until Ollama stopped it ("token repeat limit reached"), partial offload aborted with `GGML_ASSERT(id >= 0 && id < n_expert)`; turning flash attention off did not help. A small dense model ran fully on the same GPU. CPU-only works
- CPU-only speed in the same test: about 11 tokens a second for output and 50 for the prompt; about 18 GB loaded at 16K context (22 GB at 32K, which pushed the machine into swap). The first answer of an OpenCode session takes minutes, because each request carries roughly 9,000 to 10,000 tokens
- The GPU failure depends on the Ollama and llama.cpp version: re-test after each Ollama update
- Light laptop: does not fit locally; use MDL-004 instead

## Notes
License: Apache-2.0 with a usage policy. T-136 (ADR-020): CPU-only local model for repositories where hosted free providers are not allowed (ADR-006); slow, used as a private fallback.
</details>
