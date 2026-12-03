---
id: MCP-003
kind: conceptual-pattern
research_status: extracted
decision: candidate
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
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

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
