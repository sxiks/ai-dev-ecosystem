---
id: SKL-017
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Webapp Testing (Anthropic)

## Summary
Tests local web applications with Playwright: functional checks, UI debugging, screenshots and browser logs.

## Repository
https://github.com/anthropics/skills — `skills/webapp-testing/SKILL.md` (reviewed at `6e83444`)

## Official Documentation
https://github.com/anthropics/skills#readme

## Category
Skills · Domain: Frontend

## Priority
Medium

## Purpose
Tests local web applications with Playwright: functional checks, UI debugging, screenshots and browser logs.

## Key Features
- Decision tree for choosing the approach
- `scripts/with_server.py` starts the local server and runs the test
- Reconnaissance-then-action pattern and best practices

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python helper; needs Python and Playwright |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python helper; needs Python and Playwright |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python helper; needs Python and Playwright |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python helper; needs Python and Playwright |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python helper; needs Python and Playwright |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Requires Python and Playwright installed
- Its helper starts local processes (`subprocess`)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (anthropics/skills: 7.9).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: Apache 2.0; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
