---
id: SKL-052
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# Council Review

## Summary
Runs a question, plan, file or pull request through five advisors with distinct reasoning methods, anonymous peer review, a devil's advocate against the consensus and a chairman verdict.

## At a Glance

| | |
|---|---|
| Category | Skills · Decision review · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/ngmeyer/skills — `skills/productivity/council-review` (reviewed at `d0bde94`) |
| Documentation | https://github.com/ngmeyer/skills#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: installs as a `SKILL.md` skill (skills.sh installer, README); the skill names Claude Code's Agent tool (OpenCode 2: task tool and subagents) and the `haiku` model, so parallel subagents and model names must be mapped | Council steps; model names to map |
| Claude Code | Native | Documented, not tested: Claude Code plugin marketplace `ngmeyer/skills` or the skills.sh installer; uses the Agent tool for parallel advisors (SKILL.md) | — |
| Codex CLI | Adaptable | Documented, not tested: installs as a `SKILL.md` skill (skills.sh installer, README); the skill names Claude Code's Agent tool and the `haiku` model, so parallel subagents and model names must be mapped | Council steps; parallel subagents depend on the platform |
| Gemini CLI | Adaptable | Documented, not tested: installs as a `SKILL.md` skill (skills.sh installer, README); the skill names Claude Code's Agent tool and the `haiku` model, so parallel subagents and model names must be mapped | Council steps; parallel subagents depend on the platform |
| Grok Build | Adaptable | Documented, not tested: installs as a `SKILL.md` skill (skills.sh installer, README); the skill names Claude Code's Agent tool and the `haiku` model, so parallel subagents and model names must be mapped | Council steps; parallel subagents depend on the platform |

<details>
<summary>Details</summary>

## Key Features
- Five advisors: Contrarian, First Principles, Expansionist, Outsider, Executor
- Modes: standard (12 agent calls), `--quick` (5), `--adaptive`, `--confidence`, `--measure-diversity`, `--jury`
- Reads README, AGENTS.md or CLAUDE.md and the recent git log for context; pull requests through `gh pr view`
- Structural test `tests/eval.sh`

## Limitations
- Every run spends several model calls: use `--quick` for routine decisions
- Same model with different reasoning methods, not different models
- Not for questions with one right answer; the skill says so before spawning agents

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-053 (LLM Council, Pawan028), MOD-020 (Ponytail).

## Notes
License: MIT. Chosen on 2026-12-03 as the licensed alternative to `aiwithremy/claude-skills-llm-council`, which has no license (rejected, ADR-010). Install only this skill from the collection. Instruction-only apart from its test script.
</details>
