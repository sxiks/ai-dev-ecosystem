---
id: AGT-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-012]
---

# Security Reviewer (ECC)

## Summary
Security review agent for code that handles input, authentication, APIs or sensitive data: OWASP Top 10, secrets and unsafe patterns.

## Repository
https://github.com/affaan-m/ECC — `agents/security-reviewer.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Agents · Domain: Cybersecurity

## Priority
High

## Purpose
Detect and help remediate security vulnerabilities during development.

## Key Features
- Workflow: initial scan, OWASP Top 10 check, code pattern review
- Flags secrets, injection, SSRF, unsafe cryptography and access-control problems
- Lists common false positives and an emergency response section

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/security-reviewer.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/security-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- Its analysis commands are written for npm (`npm audit`, `eslint-plugin-security`); they must be adapted to Python tooling such as pip-audit before use (ADR-008)
- Final comparison with cyber-neo and Security Harness is pending (Phase 5)

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-008, ADR-012

## Related Resources
AGT-011; cyber-neo and Security Harness in `research/research-sources.md`

## Last Review
2026-12-03

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Adaptation required: replace the npm audit commands with Python equivalents.
