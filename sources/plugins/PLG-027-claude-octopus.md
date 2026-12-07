---
id: PLG-027
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, https://github.com/nyldn/claude-octopus]
---

# Claude Octopus

## Summary
Plugin that runs reviews and tasks across several model providers, packaged for Claude Code, OpenCode, Codex and Cursor.

## At a Glance

| | |
|---|---|
| Category | Plugins · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/nyldn/claude-octopus (reviewed at `6be55e0`) |
| Documentation | https://github.com/nyldn/claude-octopus |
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
License: MIT. Reference since RPT-004 (2026-12-02); resource file added on 2026-12-07. Multi-provider orchestration conflicts with option A (one model, ADR-006); 1,692 files, 186 skills.
</details>
