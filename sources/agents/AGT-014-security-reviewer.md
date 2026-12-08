---
id: AGT-014
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-002, ADR-008, ADR-012]
---

# Security Reviewer (ECC)

## Summary
Security review agent for code that handles input, authentication, APIs or sensitive data: OWASP Top 10, secrets and unsafe patterns.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/affaan-m/ECC — `agents/security-reviewer.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-008, ADR-012 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested on GPU workstation profile, 2026-12-08: OpenCode 2.4.5, the Claude Code source file rendered by `scripts/render_agents.py` (`mode: all`, read-only rules, shell on `ask`) — reviewing a file with a planted fake token, it reported the exposed secret and the fix | — |
| Claude Code | Native | Tested on GPU workstation profile, 2026-12-08: Claude Code 2.1.340, file rendered by `scripts/render_agents.py` (model `sonnet`) — reported the planted fake token as critical, with revocation, environment variable and history clean-up steps | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (PLT-003) | Prompt carried over; tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Purpose
Detect and help remediate security vulnerabilities during development.

## Key Features
- Workflow: initial scan, OWASP Top 10 check, code pattern review
- Flags secrets, injection, SSRF, unsafe cryptography and access-control problems
- Lists common false positives and an emergency response section

## Adapter Requirements
OpenCode: the source's own version (`.opencode/prompts/agents/security-reviewer.txt` plus its entry in `.opencode/opencode.json`), written for the source's OpenCode plugin; check it against the OpenCode version chosen in T-123 before use.

## Limitations
- Its analysis commands are written for npm (`npm audit`, `eslint-plugin-security`); they must be adapted to Python tooling such as pip-audit before use (ADR-008)
- Final comparison with cyber-neo and Security Harness is pending (Phase 5)

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (ECC: 8/10, historical value from RPT-001).

## Related Resources
AGT-011; cyber-neo and Security Harness in `research/research-sources.md`

## Notes
License: MIT. Adaptation required: replace the npm audit commands with Python equivalents (the 2026-12-08 pilot rendered the file as published).

</details>
