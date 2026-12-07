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

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Backend |
| Priority | High |
| Repository | https://github.com/affaan-m/ECC — `agents/python-reviewer.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-008, ADR-012 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/python-reviewer.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (PLT-003) | Prompt carried over; tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Purpose
Review Python changes for security, error handling, type hints and idiomatic code.

## Key Features
- Starts from `git diff -- '*.py'` and runs available static analysis tools
- Critical checks: SQL and command injection, path traversal, unsafe deserialization, bare `except`
- High checks: type hints, Pythonic patterns, concurrency
- Diagnostic commands, output format, approval criteria and framework checks

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/python-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Limitations
- Relies on the tools installed in the project; it does not install them

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related Resources
AGT-011

## Notes
License: MIT.

</details>
