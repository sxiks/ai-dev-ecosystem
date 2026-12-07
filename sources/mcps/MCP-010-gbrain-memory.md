---
id: MCP-010
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# GBrain Memory Layer

## Summary
Persistent memory abstraction layer for storing execution context and learned patterns.

## At a Glance

| | |
|---|---|
| Category | MCP Servers |
| Priority | Medium |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Medium |
| Claude Code | Not Verified | — | Medium |
| Codex CLI | Not Verified | — | Low |
| Gemini CLI | Not Verified | — | Low |
| Grok Build | Not Verified | — | Medium |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- GStack memory concept (ADR-003); not adopted.


## Purpose
Maintain long-term contextual memory across workflows.

## Key Features
- Persistent memory storage
- Context recall system
- Pattern retention
- Session continuity

## Advantages
- Improves long-term reasoning
- Enables adaptive workflows

## Limitations
- Requires storage backend
- Potential memory drift

## Related Resources
- Overlaps with MCP-002, PLG-002: same concept (memory and state persistence); relation type (derived, forked, extended) not yet established (D-06).

## Notes
GStack memory subsystem abstraction.

</details>
