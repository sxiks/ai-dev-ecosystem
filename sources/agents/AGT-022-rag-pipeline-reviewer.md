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

## Repository
https://github.com/affaan-m/ECC — `agents/rag-pipeline-reviewer.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Agents · Domain: AI engineering

## Priority
Medium

## Purpose
Review RAG pipelines before trusting their answers.

## Key Features
- Checks context pruning, reranking or relevance filtering, and citation handling
- Requires an evaluation harness (for example RAGAS: faithfulness, context recall and precision)
- Checks for an insufficient-context fallback
- Bash limited to read-only inspection; does not rewrite answer prompts

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | — | — |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
None for the platforms marked Adaptable.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- Does not build pipelines; pairs with `ai-engineer`

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-008, ADR-009

## Related Resources
AGT-021

## Last Review
2026-12-02

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
