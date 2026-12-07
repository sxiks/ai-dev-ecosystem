---
id: UTL-037
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/ryoppippi/ccusage]
---

# ccusage

## Summary
Local reports of token use and estimated cost across Claude Code, Codex, OpenCode, Gemini CLI and other coding agents.

## At a Glance

| | |
|---|---|
| Category | Utilities · Usage reports · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/ryoppippi/ccusage (reviewed at `2228f95`) |
| Documentation | https://github.com/ryoppippi/ccusage |
| Related ADRs | ADR-009 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `ccusage` | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `ccusage` | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `ccusage` | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `ccusage` | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `ccusage` | — |

<details>
<summary>Details</summary>

## Key Features
- Daily, weekly, monthly and session reports
- Offline pricing mode

## Limitations
- One usage ping a day unless `ccusage telemetry disable`, `DO_NOT_TRACK=1` or `--offline`

## Notes
License: MIT. Token and cost control (RPT-013).
</details>
