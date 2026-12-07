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
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with OpenCode 2 fields (PLT-001, ADR-012); the source's OpenCode package does not include this agent | Prompt carried over; tool allowlist mapped to `permissions` |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (PLT-003) | Prompt carried over; tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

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
