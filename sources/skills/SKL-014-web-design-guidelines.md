---
id: SKL-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Web Design Guidelines (Vercel)

## Summary
Reviews UI code against Vercel's Web Interface Guidelines and reports findings as `file:line`.

## Repository
https://github.com/vercel-labs/agent-skills — `skills/web-design-guidelines/SKILL.md` (reviewed at `5a37a63`)

## Official Documentation
https://github.com/vercel-labs/agent-skills#readme

## Category
Skills · Domain: UI/UX design

## Priority
High

## Purpose
Reviews UI code against Vercel's Web Interface Guidelines and reports findings as `file:line`.

## Key Features
- Reads bundled guidelines (`references/command.md`) before each review
- Rules pinned to an upstream commit with a SHA-256 hash; the agent must not fetch them
- Terse `file:line` findings

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus a bundled rules file; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus a bundled rules file; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus a bundled rules file; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus a bundled rules file; no scripts |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus a bundled rules file; no scripts |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Updating the rules is a manual step described in the skill

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (vercel-labs/agent-skills: 7.5).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: MIT; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
