---
id: MDL-009
kind: component
research_status: reviewed
decision: adopted
evidence: [https://build.nvidia.com, https://docs.api.nvidia.com/nim/reference, ADR-006, ADR-020]
---

# NVIDIA API catalog (free endpoints)

## Summary
Free trial inference endpoints of build.nvidia.com for NVIDIA Nemotron models and other open-weight models, behind one NVIDIA API key.

## At a Glance

| | |
|---|---|
| Category | Models · Hosted free tier · Domain: Cross-cutting |
| Priority | High |
| Repository | https://build.nvidia.com (hosted service) |
| Documentation | https://docs.api.nvidia.com/nim/reference |
| Related ADRs | ADR-006, ADR-020 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5): built-in `nvidia` provider, key added with `opencode auth login`; Nemotron 3.5 Lightning 30B-A3B (3.9 s), Nemotron 3.5 Super VL 120B-A12B (6.5 s) and Kimi K3.1 Pro (1 min 10 s) searched the repository with the grep tool and answered correctly; the `explore` subagent ran on Nemotron 3.5 Lightning and kept its read-only behavior | — |
| Claude Code | Adaptable | Documented, not tested: needs an Anthropic-compatible gateway such as UTL-007 (reference) | Gateway in between |
| Codex CLI | Adaptable | Documented, not tested: OpenAI-compatible endpoint configured as a custom provider | — |
| Gemini CLI | Unsupported | Documented, not tested: Gemini CLI uses Google models | — |
| Grok Build | Adaptable | Documented, not tested: custom OpenAI base URL | — |

<details>
<summary>Details</summary>

## Key Features
- One key for every model of the catalog; the key belongs to the NVIDIA account, not to a model
- Catalog seen on 2026-12-07 included Nemotron 3.5 Super VL 120B-A12B, Nemotron 3.5 Lightning 30B-A3B, Nemotron 3 Ultra 550B-A55B (MDL-008), Kimi K3.1 Pro, DeepSeek V4 Flash and Pro, and MiniMax M2.7. Tested: Nemotron 3.5 Super VL, Nemotron 3.5 Lightning, Nemotron 3 Ultra and Kimi K3.1 Pro; DeepSeek and MiniMax through this catalog not tested
- Tool calling worked in OpenCode 2 on every tested model

## Limitations
- Trial terms (prototyping); limits not published
- Free-route use is logged and used to improve NVIDIA products
- Kimi K3.1 Pro answered correctly but too slowly for everyday use (test of 2026-12-07)

## Notes
Privacy rule of ADR-006: public or personal non-sensitive code only. T-136 assignment for OpenCode 2 (ADR-020): Nemotron 3.5 Lightning is the `helper` model (`explore` subagent) and Nemotron 3.5 Super VL the fallback for `main`.
</details>
