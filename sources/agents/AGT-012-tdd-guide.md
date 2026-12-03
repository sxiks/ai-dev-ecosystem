---
id: AGT-012
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-012]
---

# TDD Guide (ECC)

## Summary
Test-driven development agent that enforces red, green and refactor with a test run at each step and a coverage check.

## Repository
https://github.com/affaan-m/ECC — `agents/tdd-guide.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Agents · Domain: Backend (cross-domain role)

## Priority
High

## Purpose
Write tests first and keep them green while implementing and refactoring.

## Key Features
- Six-step cycle: failing test, verify failure, minimal implementation, verify pass, refactor, verify coverage
- Required test types, edge cases and test anti-patterns
- Quality checklist and an eval-driven addendum

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/tdd-guide.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/tdd-guide.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- Its commands are written for npm (`npm test`, `npm run test:coverage`); they must be adapted to pytest before use (ADR-008)
- The 80% coverage target is the source's, not a project rule

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-008, ADR-012

## Related Resources
AGT-007 (concept it implements)

## Last Review
2026-12-03

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Adaptation required: replace the npm commands with pytest and coverage.py equivalents.
