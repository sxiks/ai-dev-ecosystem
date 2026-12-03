---
id: AGT-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-012]
---

# Python Reviewer (ECC)

## Summary
Python review agent: diff of `.py` files, static analysis (ruff, mypy, pylint, black) and Python-specific risks by severity.

## Repository
https://github.com/affaan-m/ECC — `agents/python-reviewer.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Agents · Domain: Backend

## Priority
High

## Purpose
Review Python changes for security, error handling, type hints and idiomatic code.

## Key Features
- Starts from `git diff -- '*.py'` and runs available static analysis tools
- Critical checks: SQL and command injection, path traversal, unsafe deserialization, bare `except`
- High checks: type hints, Pythonic patterns, concurrency
- Diagnostic commands, output format, approval criteria and framework checks

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/python-reviewer.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Cursor | Not Verified | — | — |

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/python-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- Relies on the tools installed in the project; it does not install them

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-008, ADR-012

## Related Resources
AGT-011

## Last Review
2026-12-03

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
