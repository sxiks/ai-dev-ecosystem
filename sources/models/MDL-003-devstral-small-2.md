---
id: MDL-003
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# Devstral Small 2 (24B)

## Summary
Mistral's dense 24B agentic coding model, 256K context, image input, 68.0% on SWE-bench Verified according to Mistral.

## At a Glance

| | |
|---|---|
| Category | Models · Local open-weight · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512 (Ollama: `devstral-small-2`) |
| Documentation | https://mistral.ai/news/devstral-2-vibe-cli |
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
- Built for exploring codebases and editing several files
- About 14 GB at Q4_K_M (third-party summary)

## Limitations
- **Possible slowness:** dense model; on a GPU workstation every token uses all 24B parameters on the CPU, much slower than MDL-001 and MDL-002
- Light laptop: does not fit
- Not tested in the 2026-12-07 round: it does not fit an 8 GB GPU, and CPU-only it would be several times slower than MDL-002

## Notes
License: Apache-2.0 (the larger Devstral 2 uses a modified MIT license). Adopted with the slowness note at the maintainer's request (2026-12-03).
</details>
