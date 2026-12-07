---
id: PLG-017
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Security Guidance (official plugin)

## Summary
Security review of generated code: pattern-based warnings on edits, model review of the diff when Claude stops, and a commit reviewer.

## At a Glance

| | |
|---|---|
| Category | Plugins · Claude Code plugin · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/security-guidance` (reviewed at `e599fbc`) |
| Documentation | https://github.com/anthropics/claude-plugins-official#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | SKL-018 security-review skill and Semgrep (MCP-019, SKL-020) |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | SKL-018 security-review skill and Semgrep (MCP-019, SKL-020) |
| Gemini CLI | Platform-Specific | Claude Code plugin format | SKL-018 security-review skill and Semgrep (MCP-019, SKL-020) |
| Grok Build | Platform-Specific | Claude Code plugin format | SKL-018 security-review skill and Semgrep (MCP-019, SKL-020) |

<details>
<summary>Details</summary>

## Key Features
- Warnings on edits
- Diff review on Stop
- Commit reviewer

## Adapter Requirements
None on Claude Code.

## Limitations
- Uses hooks; the diff review calls the model and spends usage

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
