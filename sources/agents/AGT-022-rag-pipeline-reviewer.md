---
id: AGT-022
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-009]
---

# RAG Pipeline Reviewer (ECC)

## Summary
Read-only review agent for retrieval-augmented generation: retrieval quality, chunking, embeddings, evaluation and citations.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: AI engineering |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `agents/rag-pipeline-reviewer.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-008, ADR-009 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | — | — |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

<details>
<summary>Details</summary>

## Purpose
Review RAG pipelines before trusting their answers.

## Key Features
- Checks context pruning, reranking or relevance filtering, and citation handling
- Requires an evaluation harness (for example RAGAS: faithfulness, context recall and precision)
- Checks for an insufficient-context fallback
- Bash limited to read-only inspection; does not rewrite answer prompts

## Adapter Requirements
None for the platforms marked Adaptable.

## Limitations
- Does not build pipelines; pairs with `ai-engineer`

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related Resources
AGT-021

## Notes
License: MIT.

</details>
