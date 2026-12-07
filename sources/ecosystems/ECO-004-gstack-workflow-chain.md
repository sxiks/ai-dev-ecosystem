---
id: ECO-004
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# GStack Workflow Chain

## Summary
Opinionated execution pipeline defining structured workflow stages for AI-assisted development.

## At a Glance

| | |
|---|---|
| Category | Ecosystems |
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
- GStack is a knowledge reference only (ADR-003); its workflow chain is not adopted. The project's workflow is WKF-001.


## Purpose
Define structured end-to-end execution flow for tasks.

## Key Features
- Sequential workflow stages
- Opinionated execution flow
- Task lifecycle management
- Structured delivery pipeline

## Workflow Stages
- CEO: High-level intent definition
- Design: System and solution design
- Build: Implementation phase
- Ship: Delivery phase
- Reflect: Post-execution analysis

## Inputs
- User intent
- Project requirements

## Outputs
- Structured execution lifecycle

## Advantages
- Clear execution lifecycle
- Strong structure for beginners
- Enforces discipline

## Limitations
- Highly opinionated
- Redundant with Superpowers workflow model

## Knowledge Extraction Score
7/10

## Architectural Role
Execution lifecycle framework

## Notes
Reference-only workflow model.

</details>
