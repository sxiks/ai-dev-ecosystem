---
id: MOD-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# CC Safety Net

## Summary
Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs.

## At a Glance

| | |
|---|---|
| Category | Mods · Cross-environment guard · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/kenryu42/claude-code-safety-net (reviewed at `dca2a22`) |
| Documentation | https://github.com/kenryu42/claude-code-safety-net#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the source lists OpenCode as supported (README, Supported coding CLIs; also GitHub Copilot CLI) and ships an OpenCode 2 host (`src/hosts/opencode/v2.ts`; ADR-012) | — |
| Claude Code | Fully Compatible | Documented, not tested: the source lists Claude Code as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Grok Build | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |

<details>
<summary>Details</summary>

## Key Features
- Parses what a command does before it runs
- Blocks destructive commands and secret access
- Installation guides per coding CLI

## Adapter Requirements
Installed per platform with the source's own installation guide; on OpenCode as a plugin, elsewhere as hooks.

## Limitations
- The README carries sponsor links to model relay services, unrelated to the tool

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Replaces the need for a per-platform guard; complements the `blast-radius` mod on Claude Code.

## Notes
License: MIT.

</details>
