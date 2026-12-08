---
id: MDL-004
kind: component
research_status: reviewed
decision: adopted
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
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-07 (OpenCode 2.4.5): built-in `groq` provider, key added with `opencode auth login`; the free tier rejected every agent request as too large for its per-minute token limit (Qwen3.8 27B: 7,000 input tokens a minute, request of about 7,800; gpt-oss-120b: 8,000 tokens a minute, request of about 10,000) | — (the free-tier limit, not the platform, blocks agent sessions) |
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
- The per-minute token limit is smaller than one OpenCode 2 agent request with the default tools and MCP servers (test of 2026-12-07)
- Models are retired often
- Exact limits are on the console Limits page

## Notes
Planned as the main option for a light laptop; the 2026-12-07 test showed the free tier cannot carry an OpenCode 2 agent session, so it is not in the T-136 assignment (ADR-020). Key in an environment variable (ADR-011) or in OpenCode's credential store.
</details>
