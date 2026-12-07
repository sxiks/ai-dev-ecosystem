---
id: MDL-005
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# OpenRouter free models

## Summary
Models with IDs ending in `:free` behind one OpenAI-compatible API key.

## At a Glance

| | |
|---|---|
| Category | Models · Hosted free tier · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://openrouter.ai (hosted service) |
| Documentation | https://openrouter.ai/docs (limits page; not opened from the research environment) |
| Related ADRs | ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenAI-compatible endpoint configured as an OpenCode 2 provider; key with `{env:NAME}` (ADR-012) | — |
| Claude Code | Adaptable | Documented, not tested: needs an Anthropic-compatible gateway, such as UTL-007 FreeLLMAPI (reference) | Gateway in between |
| Codex CLI | Adaptable | Documented, not tested: OpenAI-compatible endpoint as a Codex model provider in `config.toml` | — |
| Gemini CLI | Unsupported | No route documented: PLT-004 describes Gemini models only | — |
| Grok Build | Unsupported | No route documented in the sources consulted | — |

<details>
<summary>Details</summary>

## Key Features
- 20 requests a minute; 50 a day, or 1,000 a day after buying at least 10 credits (observed November 2026)

## Limitations
- The free roster changes often
- Some free models' providers may log or train on prompts: check each model page

## Notes
Selective: check the data policy of each free model; privacy rule of ADR-006.
</details>
