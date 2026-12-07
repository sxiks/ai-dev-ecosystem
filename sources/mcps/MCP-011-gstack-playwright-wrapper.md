---
id: MCP-011
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# GStack Playwright Wrapper

## Summary
Automation layer built on top of Playwright for structured workflow execution.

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
- Superseded by MCP-005 Playwright MCP; the GStack wrapper is reference only (ADR-003).


## Purpose
Enable controlled browser automation within GStack workflows.

## Key Features
- Playwright abstraction layer
- Workflow automation hooks
- Structured browser tasks
- Execution scripting

## Advantages
- Structured automation
- Reusable execution layer

## Limitations
- Browser dependency
- Setup overhead

## Related Resources
- Overlaps with MCP-001, MCP-005: same concept (browser automation); relation type (derived, forked, extended) not yet established (D-06).

## Notes
GStack automation extension layer.

</details>
