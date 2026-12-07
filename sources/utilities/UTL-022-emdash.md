---
id: UTL-022
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Emdash Classic

## Summary
Open-source desktop app that runs coding agents in parallel git worktrees, locally or over SSH, and opens their diffs and pull requests.

## At a Glance

| | |
|---|---|
| Category | Utilities · Agentic development environment · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/generalaction/emdash (reviewed at `721142f`) |
| Documentation | https://github.com/generalaction/emdash#readme |
| Related ADRs | ADR-005 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `opencode` in its provider list (agents/integrations/providers.md) | — |
| Claude Code | Fully Compatible | Documented, not tested: `claude` in its provider list | — |
| Codex CLI | Fully Compatible | Documented, not tested: `codex` in its provider list | — |
| Gemini CLI | Unsupported | Not in its provider list (agents/integrations/providers.md) | Run Gemini CLI in a plain terminal or with UTL-023 Orca |
| Grok Build | Fully Compatible | Documented, not tested: `cursor` in its provider list | — |

<details>
<summary>Details</summary>

## Key Features
- Parallel agents in git worktrees, local or over SSH
- Detects installed agent CLIs
- Linux x64 build

## Limitations
- Optional telemetry: launch with `TELEMETRY_ENABLED=false` or turn it off in Settings
- The team product (Emdash) is separate and not open source

## Related Resources
UTL-023 Orca, UTL-024 Claude Squad.

## Notes
License: Apache-2.0. Base of the setup guides of Phase 8 (T-123), with UTL-023.
</details>
