---
id: MDL-006
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006, https://ai.google.dev/pricing]
---

# Gemini API free tier

## Summary
Google's Gemini API free tier with long context (about 1M tokens), usable directly by Gemini CLI.

## At a Glance

| | |
|---|---|
| Category | Models · Hosted free tier · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://ai.google.dev (hosted service) |
| Documentation | https://ai.google.dev (rate limits shown in AI Studio) |
| Related ADRs | ADR-006 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5): built-in `google` provider, key added with `opencode auth login`; Gemini 3.6 Flash and Gemini 3.5 Flash-Lite searched the repository with the grep tool and answered correctly (5.7 s and 12.7 s); Gemini 3.5 Flash-Lite called Engram tools on its own | — |
| Claude Code | Adaptable | Documented, not tested: needs an Anthropic-compatible gateway, such as UTL-007 FreeLLMAPI (reference) | Gateway in between |
| Codex CLI | Adaptable | Documented, not tested: Gemini's OpenAI-compatible endpoint as a Codex model provider | — |
| Gemini CLI | Native | Documented, not tested: Gemini CLI runs Gemini models (PLT-004) | — |
| Grok Build | Unsupported | No route documented in the sources consulted | — |

<details>
<summary>Details</summary>

## Key Features
- About 1M tokens of context
- No card required
- Free models (pricing page, December 2026): the Flash and Flash-Lite families (Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite) and Gemma 4; Pro models are paid only

## Limitations
- **Privacy:** under the Gemini API Additional Terms effective 2026-03-23, content sent to unpaid services (AI Studio and the unpaid API quota) and the responses are used to provide, improve and develop Google products and machine-learning technologies, and human reviewers may read them; the earlier regional limit (outside the EEA, Switzerland and the UK) is no longer stated (re-checked 2026-12-06, RPT-011). An account with an active Cloud Billing account counts as a paid service
- Limits are shown per project in AI Studio only
- OpenCode shows a cost estimate from catalog prices even on the free tier; whether a key is on the free tier is checked in AI Studio
- On 2026-12-08 Gemini 3.6 Flash and 3.8 Flash often refused requests with "high demand" on the free tier, while 3.5 Flash-Lite kept answering; keep the fallback of ADR-020 at hand

## Notes
Adopted at the maintainer's request (2026-12-03) under the privacy rule of ADR-006: never with private code, client code or study and partner repositories. Gemini 3.5 Flash-Lite is the `main` model of the T-136 assignment for OpenCode 2 since 2026-12-08 (Gemini 3.6 Flash before; ADR-020).
</details>
