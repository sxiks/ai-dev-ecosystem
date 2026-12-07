---
id: MCP-003
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Tool Orchestration MCP

## Summary
MCP server responsible for coordinating multiple tools and agents in unified workflows.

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
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- No concrete source; tool coordination is done by the platforms and by MCP-020 Docker MCP Gateway where needed.


## Purpose
Orchestrate execution of multiple tools in structured pipelines.

## Key Features
- Tool chaining
- Workflow orchestration
- Multi-agent coordination
- Execution routing

## Inputs
- Tool requests
- Workflow definitions

## Outputs
- Orchestrated execution results

## Workflow Role
Coordination layer

## Dependencies
Planner Agent

## Failure Modes
- Execution conflicts
- Pipeline deadlocks

## Notes
Core orchestration backbone for agent systems.

</details>
