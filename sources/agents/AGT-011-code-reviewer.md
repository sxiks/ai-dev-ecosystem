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

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Backend (cross-domain role) |
| Priority | High |
| Repository | https://github.com/affaan-m/ECC — `agents/code-reviewer.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-008, ADR-012 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source ships an OpenCode version (`.opencode/prompts/agents/code-reviewer.txt`, `.opencode/opencode.json`); the source's OpenCode package targets OpenCode 2.x, and its OpenCode 1 configuration keys are normalized by OpenCode 2 (`.opencode/README.md`; ADR-012) | Defined for the source's OpenCode plugin |
| Claude Code | Native | Documented, not tested: Claude Code subagent format (`agents/`) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (PLT-003) | Prompt carried over; tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Purpose
Review changed code for security, quality and maintainability with low noise.

## Key Features
- Starts from `git diff` and reads surrounding code before judging
- Confidence filtering (report only above 80% confidence) and a four-question pre-report gate
- HIGH and CRITICAL findings require proof; returning zero findings is acceptable
- Checklist by severity: security, code quality, performance, best practices

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/code-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Limitations
- Part of its checklist targets React, Next.js and Node.js; for Python code `python-reviewer` complements it
- Overlaps with Superpowers' code reviewer, which stays inside the Superpowers workflow (ADR-008)

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related Resources
AGT-003 (concept it implements); AGT-012, AGT-013

## Notes
License: MIT.

</details>
