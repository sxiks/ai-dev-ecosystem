---
id: SKL-021
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Differential Review (Trail of Bits)

## Summary
Security-focused review of code changes: depth by codebase size, git blame context, blast radius and test coverage, with a Markdown report.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/trailofbits/skills — `plugins/differential-review/skills/differential-review/SKILL.md` (reviewed at `149d7b2`) |
| Documentation | https://github.com/trailofbits/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; no scripts |
| Codex CLI | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Gemini CLI | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Grok Build | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |

<details>
<summary>Details</summary>

## Key Features
- Risk triggers and codebase size strategy
- Blast radius by counting callers; checks test coverage of modified code
- Quality checklist and report format

## Adapter Requirements
Skill directory copied to the platform's skills location (PLT-001 to PLT-005). On platforms other than Claude Code, the plugin subagent `adversarial-modeler` needs an adapter or its step is done by the main agent; adapter files are kept with the setup automation (ADR-007).

## Limitations
- License CC BY-SA 4.0 (ADR-010)
- Its high-risk phase delegates to a Claude Code plugin subagent (`differential-review:adversarial-modeler`, in `plugins/differential-review/agents/`)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (trailofbits/skills: 7.8).

## Notes
License: CC BY-SA 4.0.

</details>
