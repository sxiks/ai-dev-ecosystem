---
id: MCP-009
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Command Abstraction MCP

## Summary
System that standardizes execution commands across different AI environments.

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
| Codex CLI | Not Verified | — | High |
| Gemini CLI | Not Verified | — | High |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- GStack concept (ADR-003); no concrete source.


## Purpose
Normalize CLI and tool execution formats.

## Key Features
- Command normalization
- Cross-platform syntax mapping
- Execution standardization
- Compatibility layer

## Notes
Critical ECC execution standardization layer.

</details>
