---
id: SKL-058
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# The Elements of Style (writing-clearly-and-concisely)

## Summary
William Strunk Jr.'s The Elements of Style (1918) as a skill the agent applies when it writes documentation, commit messages, error text or other prose.

## At a Glance

| | |
|---|---|
| Category | Skills · Writing · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/obra/the-elements-of-style (reviewed at `05fc4f0`) |
| Documentation | https://github.com/obra/the-elements-of-style#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `.opencode` package of the source | — |
| Claude Code | Native | Documented, not tested: Claude Code plugin (`.claude-plugin`) | — |
| Codex CLI | Fully Compatible | Documented, not tested: Codex plugin (`.codex-plugin`) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: Gemini CLI extension (`gemini-extension.json`) | — |
| Grok Build | Fully Compatible | Documented, not tested: Cursor plugin (`.cursor-plugin`) | — |

<details>
<summary>Details</summary>

## Key Features
- One skill, no session-start injection

## Limitations
- Rules from 1918: apply with judgment

## Related Resources
SKL-059.

## Notes
License: public domain (declared in `plugin.json`; no license file).
</details>
