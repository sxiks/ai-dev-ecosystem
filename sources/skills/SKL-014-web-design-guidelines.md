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

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: UI/UX design |
| Priority | High |
| Repository | https://github.com/vercel-labs/agent-skills — `skills/web-design-guidelines/SKILL.md` (reviewed at `5a37a63`) |
| Documentation | https://github.com/vercel-labs/agent-skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus a bundled rules file; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus a bundled rules file; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus a bundled rules file; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus a bundled rules file; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus a bundled rules file; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Reads bundled guidelines (`references/command.md`) before each review
- Rules pinned to an upstream commit with a SHA-256 hash; the agent must not fetch them
- Terse `file:line` findings

## Limitations
- Updating the rules is a manual step described in the skill

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (vercel-labs/agent-skills: 7.5).

## Notes
License: MIT.

</details>
