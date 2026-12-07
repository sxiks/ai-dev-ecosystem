---
id: AGT-004
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Ship Agent

## Summary
Agent responsible for final packaging, deployment preparation and delivery of outputs.

## At a Glance

| | |
|---|---|
| Category | Agents |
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
- Superseded by the Superpowers finishing-a-development-branch skill (WKF-001); deployment by AGT-027 Deployment Engineer.


## Purpose
Finalize and prepare deliverables for production or integration.

## Key Features
- Packaging
- Deployment preparation
- Release structuring
- Final validation

## Inputs
- Validated outputs
- Review reports
- Release constraints

## Outputs
- Final deliverables
- Deployment-ready artifacts
- Release bundles

## Workflow Role
Delivery layer

## Related Skills
- Spec-driven workflow
- Execution orchestration

## Dependencies
Review Agent

## Failure Modes
- Incomplete packaging
- Missing dependencies

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): AGT-027 (wshobson `deployment-engineer`); all-deploy (candidate, Phase 3).

## Notes
Final stage of Superpowers execution chain.

</details>
