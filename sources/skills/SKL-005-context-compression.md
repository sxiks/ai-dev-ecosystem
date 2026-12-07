---
id: SKL-005
kind: conceptual-pattern
research_status: reviewed
decision: reference
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Context Compression Skill

## Summary
Skill for reducing large context into high-density, relevant representations.

## At a Glance

| | |
|---|---|
| Category | Skills |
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
- No concrete source; context compression is covered in part by SKL-006 Caveman (reference).


## Purpose
Optimize token usage and improve reasoning efficiency.

## Key Features
- Information summarization
- Signal extraction
- Noise reduction
- Context prioritization

## Inputs
- Large context blocks
- Documentation
- Logs

## Outputs
- Compressed context representations
- Key information summaries

## Workflow Role
Optimization layer

## Related Agents
- Review Agent

## Dependencies
None

## Failure Modes
- Loss of critical information
- Over-compression

## Related Resources
- Concrete components (RPT-003 architecture review, 2026-12-02): caveman `caveman-compress` (SKL-006, reference); no compression skill adopted.

## Notes
Critical for long-context agent systems.

</details>
