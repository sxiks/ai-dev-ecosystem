---
id: SKL-053
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# LLM Council (Pawan028)

## Summary
Council skill with quick, standard and deep modes, a single-chat protocol for agents without subagents, adapters for AGENTS.md and Cursor, and an optional multi-model runner.

## At a Glance

| | |
|---|---|
| Category | Skills · Decision review · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/Pawan028/llm-council (reviewed at `8742d05`) |
| Documentation | https://github.com/Pawan028/llm-council#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: `adapters/AGENTS.md` appended to the project's AGENTS.md (README) | Instruction rules, not a skill |
| Claude Code | Fully Compatible | Documented, not tested: `SKILL.md` skill (README) | — |
| Codex CLI | Adaptable | Documented, not tested: `adapters/AGENTS.md` (README) | Instruction rules |
| Gemini CLI | Adaptable | Documented, not tested: `adapters/AGENTS.md` in GEMINI.md (README) | Instruction rules |
| Grok Build | Fully Compatible | Documented, not tested: `adapters/cursor/llm-council.mdc` rule (README) | — |

<details>
<summary>Details</summary>

## Key Features
- Quick, standard and deep modes
- Sealed-rounds protocol for agents without subagents
- `scripts/council.py`: one model per seat through any OpenAI-compatible endpoint

## Limitations
- The multi-model runner sends the question to external providers and needs an API key in `COUNCIL_API_KEY`
- Last commit 2026-09-28

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-052 (Council Review).

## Notes
License: MIT. Reference: SKL-052 covers the council; this one is kept for its single-chat protocol and multi-model runner.
</details>
