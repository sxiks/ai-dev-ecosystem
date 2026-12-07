---
id: UTL-007
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# FreeLLMAPI

## Summary
Self-hosted gateway that puts the free tiers of many model providers behind one OpenAI-compatible and Anthropic-compatible endpoint.

## At a Glance

| | |
|---|---|
| Category | Utilities · Model gateway · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/tashfeenahmed/freellmapi (reviewed at `49fac9f`) |
| Documentation | https://github.com/tashfeenahmed/freellmapi#readme |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: OpenAI-compatible endpoint configured as a custom provider | — |
| Claude Code | Fully Compatible | Documented, not tested: `/v1/messages` endpoint and `freellmapi launch` (README) | Model quality depends on the free provider |
| Codex CLI | Fully Compatible | Documented, not tested: `freellmapi launch-codex` (README) | — |
| Gemini CLI | Adaptable | Documented, not tested: listed as compatible (README) | — |
| Grok Build | Not Verified | Not listed by the source | — |

<details>
<summary>Details</summary>

## Key Features
- Automatic failover across providers
- Desktop builds and Docker

## Limitations
- Code is sent to many third-party free tiers with different terms and data use
- Live catalog is paid ($19 a year); free installs get a monthly snapshot

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
ADR-006 (Models, reserved).

## Notes
License: MIT. Reference until the Models layer is decided (T-121).
</details>
