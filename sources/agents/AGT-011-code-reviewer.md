---
id: AGT-011
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-012]
---

# Code Reviewer (ECC)

## Summary
Code review agent that reports only findings it can prove: exact line, concrete failure mode, context read and defensible severity.

## Repository
https://github.com/affaan-m/ECC — `agents/code-reviewer.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Agents · Domain: Backend (cross-domain role)

## Priority
High

## Purpose
Review changed code for security, quality and maintainability with low noise.

## Key Features
- Starts from `git diff` and reads surrounding code before judging
- Confidence filtering (report only above 80% confidence) and a four-question pre-report gate
- HIGH and CRITICAL findings require proof; returning zero findings is acceptable
- Checklist by severity: security, code quality, performance, best practices

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/code-reviewer.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/code-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- Part of its checklist targets React, Next.js and Node.js; for Python code `python-reviewer` complements it
- Overlaps with Superpowers' code reviewer, which stays inside the Superpowers workflow (ADR-008)

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-008, ADR-012

## Related Resources
AGT-003 (concept it implements); AGT-012, AGT-013

## Last Review
2026-12-03

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
