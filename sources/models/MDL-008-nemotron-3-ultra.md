---
id: MDL-008
kind: component
research_status: reviewed
decision: selective
evidence: [research/reports/RPT-010-new-sources.md, https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3-ultra-550b-a55b]
---

# Nemotron 3 Ultra (NVIDIA API trial)

## Summary
NVIDIA's open-weight 550B MoE model (55B active, 1M context) through the free trial endpoint of build.nvidia.com.

## At a Glance

| | |
|---|---|
| Category | Models · Hosted free tier · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b |
| Documentation | https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3-ultra-550b-a55b |
| Related ADRs | ADR-006 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5): built-in `nvidia` provider (`nvidia/nvidia/nemotron-3-ultra-550b-a55b`), key added with `opencode auth login`; searched the repository with the grep tool and answered correctly in 6.2 s. Through OpenRouter (`:free`) the same model ran at 2.6 tokens a second | — |
| Claude Code | Adaptable | Documented, not tested: needs an Anthropic-compatible gateway such as UTL-007 (reference) | Gateway in between |
| Codex CLI | Adaptable | Documented, not tested: OpenAI-compatible endpoint configured as a custom provider | — |
| Gemini CLI | Unsupported | Documented, not tested: Gemini CLI uses Google models | — |
| Grok Build | Adaptable | Documented, not tested: custom OpenAI base URL | — |

<details>
<summary>Details</summary>

## Key Features
- Tool calling
- 1M context

## Limitations
- Trial terms (prototyping); limits not published
- Free-route use is logged and used to improve NVIDIA products

## Notes
Model license: OpenMDW-1.1. Privacy rule of ADR-006: public or personal non-sensitive code only. `escalation` model of the T-136 assignment for OpenCode 2, chosen by hand (ADR-020); other models of the same free catalog: MDL-009.
</details>
