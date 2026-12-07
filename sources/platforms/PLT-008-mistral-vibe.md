---
id: PLT-008
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Mistral Vibe

## Summary
Terminal coding agent from Mistral, built for the Devstral models.

## At a Glance

| | |
|---|---|
| Category | Platforms · Alternative coding agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/mistralai/mistral-vibe (reviewed at `0634fdb`) |
| Documentation | https://github.com/mistralai/mistral-vibe#readme |
| Related ADRs | ADR-005, ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Alternative platform, reference only | — |
| Claude Code | Not Verified | Alternative platform, reference only | — |
| Codex CLI | Not Verified | Alternative platform, reference only | — |
| Gemini CLI | Not Verified | Alternative platform, reference only | — |
| Grok Build | Not Verified | Alternative platform, reference only | — |

<details>
<summary>Details</summary>

## Key Features
- Pairs with MDL-003 Devstral Small 2
- ACP

## Limitations
- Telemetry and crash reports on until `enable_telemetry = false`

## Notes
License: Apache-2.0.
</details>
