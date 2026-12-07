---
id: PLG-028
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, https://github.com/openai/codex-plugin-cc]
---

# Codex Plugin for Claude Code

## Summary
Official OpenAI plugin that runs Codex from inside Claude Code for reviews and delegated tasks.

## At a Glance

| | |
|---|---|
| Category | Plugins · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/openai/codex-plugin-cc (reviewed at `db52e28`) |
| Documentation | https://github.com/openai/codex-plugin-cc |
| Related ADRs | ADR-011 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference only | — |
| Claude Code | Not Verified | Reference only | — |
| Codex CLI | Not Verified | Reference only | — |
| Gemini CLI | Not Verified | Reference only | — |
| Grok Build | Not Verified | Reference only | — |

<details>
<summary>Details</summary>

## Key Features

## Limitations

## Notes
License: Apache-2.0. Reference since RPT-004 (2026-12-02); resource file added on 2026-12-07. Needs an OpenAI plan or API key; a second model inside Claude Code is option B or C (ADR-006).
</details>
