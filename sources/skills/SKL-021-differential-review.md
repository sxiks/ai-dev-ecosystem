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

## Repository
https://github.com/trailofbits/skills — `plugins/differential-review/skills/differential-review/SKILL.md` (reviewed at `149d7b2`)

## Official Documentation
https://github.com/trailofbits/skills#readme

## Category
Skills · Domain: Cybersecurity

## Priority
Medium

## Purpose
Security-focused review of code changes: depth by codebase size, git blame context, blast radius and test coverage, with a Markdown report.

## Key Features
- Risk triggers and codebase size strategy
- Blast radius by counting callers; checks test coverage of modified code
- Quality checklist and report format

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; no scripts |
| Codex CLI | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Gemini CLI | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |
| Cursor | Partially Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005); the high-risk phase delegates to a Claude Code plugin subagent | Review workflow preserved; delegated adversarial modeling lost or done by the main agent |

## Adapter Requirements
Skill directory copied to the platform's skills location (PLT-001 to PLT-005). On platforms other than Claude Code, the plugin subagent `adversarial-modeler` needs an adapter or its step is done by the main agent; adapter files are kept with the setup automation (ADR-007).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- License CC BY-SA 4.0 (ADR-010)
- Its high-risk phase delegates to a Claude Code plugin subagent (`differential-review:adversarial-modeler`, in `plugins/differential-review/agents/`)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (trailofbits/skills: 7.8).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: CC BY-SA 4.0; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
