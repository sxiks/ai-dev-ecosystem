---
id: MDL-004
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-007-models.md, docs/reviews/RPT-007-architecture-review.md, ADR-006]
---

# Groq free tier

## Summary
Hosted inference with a free plan for gpt-oss-120b, gpt-oss-20b and Qwen3.8 27B through an OpenAI-compatible API.

## At a Glance

| | |
|---|---|
| Category | Models · Hosted free tier · Domain: Cross-cutting |
| Priority | High |
| Repository | https://groq.com (hosted service) |
| Documentation | https://console.groq.com/docs (rate limits page; not opened from the research environment) |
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
- Observed in November 2026 by third-party trackers: 30 requests a minute, 1,000 requests and 200,000 tokens a day per model
- No card required. Third-party tables say free-tier data is not used for training; **not verified** against an official Groq statement (re-checked 2026-12-06, RPT-011); treat as unknown under the privacy rule of ADR-006

## Limitations
- 200,000 tokens a day is used up quickly by an agent session
- Models are retired often
- Exact limits are on the console Limits page

## Notes
Main option for a light laptop. Key in an environment variable (ADR-011).
</details>
