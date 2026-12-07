---
id:
kind: component                 # component | conceptual-pattern
research_status: not-researched # not-researched | extracted | report-backed | reviewed | verified
decision: candidate             # candidate | adopted | selective | reference | rejected | superseded
environment: unknown            # installed | not-installed | unknown
evidence: []                    # reports, reviews, ADRs or source links that support the values above
---

# Resource Name

## Summary
One sentence. Used by the category index and the catalog.

## At a Glance

| | |
|---|---|
| Category | <Layer> · <type> · Domain: <one or more ADR-009 domains, separated by ";"> |
| Priority | Critical, High, Medium or Low |
| Repository | <URL> (reviewed at `<commit>`) |
| Documentation | <URL> |
| Related ADRs | <ADR-NNN, ...> |
| Invocation | Agents and subagents only (ADR-019): primary, subagent or both |
| Model assignment | Agents and subagents only (ADR-020): C: <helper, main or escalation> · B: <plan, build, review, search or docs> |
| Last review | <YYYY-MM-DD> |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | — | — |
| Claude Code | Not Verified | — | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Grok Build | Not Verified | — | — |

<details>
<summary>Details</summary>

## Purpose
Only if it adds something to the Summary.

## Key Features
-

## Adapter Requirements
Only for platforms marked Adaptable or Partially Compatible: target location, format, field mapping and lost functionality.

## Advantages
- Only what is specific to this resource.

## Limitations
-

## Evaluation
Knowledge Extraction Score, as defined in `research/research-protocol.md` (Evaluation), with the score of every criterion; or why it was not scored.

## Related Resources

## Notes
License and facts specific to this resource. Rules that apply to every resource are listed once in `sources/CATALOG.md` and are not repeated here.

</details>
