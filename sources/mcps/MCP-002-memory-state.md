---
id: MCP-002
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Memory State MCP

## Summary
MCP server providing persistent memory and state management for agent workflows.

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

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- No source researched for a memory MCP server. The workstation's Engram memory (ADR-012) is reviewed in Phase 8 (T-127).


## Purpose
Maintain persistent context across multi-step agent executions.

## Key Features
- State persistence
- Context retention
- Session memory
- Cross-task continuity

## Inputs
- State updates
- Context data

## Outputs
- Persistent memory state

## Workflow Role
Context persistence layer

## Dependencies
None

## Failure Modes
- State corruption
- Memory inconsistency

## Related Resources
- Overlaps with MCP-010, PLG-002: same concept (memory and state persistence); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Essential for multi-step reasoning workflows.

</details>
