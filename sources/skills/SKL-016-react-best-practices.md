---
id: SKL-016
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# React Best Practices (Vercel)

## Summary
React and Next.js performance rules from Vercel Engineering, grouped by priority.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Frontend |
| Priority | Medium |
| Repository | https://github.com/vercel-labs/agent-skills — `skills/react-best-practices/SKILL.md` (reviewed at `5a37a63`) |
| Documentation | https://github.com/vercel-labs/agent-skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus rule files; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus rule files; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus rule files; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus rule files; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus rule files; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Eight rule categories, from eliminating waterfalls and bundle size to rendering and advanced patterns
- Quick reference and one file per rule (`rules/`)
- Applies when writing, reviewing or refactoring React or Next.js

## Limitations
- Focused on performance, not on general architecture

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (vercel-labs/agent-skills: 7.5).

## Notes
License: MIT.

</details>
