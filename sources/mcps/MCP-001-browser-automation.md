---
id: MCP-001
kind: conceptual-pattern
research_status: extracted
decision: candidate
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Browser Automation MCP

## Summary
MCP server enabling automated browser control and interaction workflows.

## At a Glance

| | |
|---|---|
| Category | MCP Servers |
| Priority | High |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Enable AI-driven browser automation for testing and interaction.

## Key Features
- Browser control
- UI automation
- Navigation scripting
- Interaction simulation

## Inputs
- Automation commands
- Navigation instructions

## Outputs
- Browser actions
- UI state results

## Workflow Role
Execution and validation layer

## Dependencies
None

## Failure Modes
- UI instability
- Selector breakage

## Related Resources
- Overlaps with MCP-005, MCP-011: same concept (browser automation); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Core automation component from Superpowers ecosystem.

</details>
