---
id: MDL-005
kind: component
research_status: reviewed
decision: selective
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
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5): built-in `openrouter` provider, key added with `opencode auth login`; `nvidia/nemotron-3-ultra-550b-a55b:free` answered (slow: 2.6 tokens a second) | — |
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
- Paid models fail on an account with little credit: OpenCode asks for the model's full output limit (256,000 tokens on the models tried) and OpenRouter refuses requests whose possible cost exceeds the balance (test of 2026-12-07)

## Notes
Selective: check the data policy of each free model; privacy rule of ADR-006.
</details>
