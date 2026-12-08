---
id: SKL-068
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/Egonex-AI/Understand-Anything]
---

# Understand Anything

## Summary
Builds a knowledge graph of a codebase with plain-language summaries, onboarding and diff impact.

## At a Glance

| | |
|---|---|
| Category | Skills · Code understanding · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/Egonex-AI/Understand-Anything (reviewed at `b232f35`) |
| Documentation | https://github.com/Egonex-AI/Understand-Anything |
| Related ADRs | ADR-010 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested 2026-12-08 (OpenCode 2.4.5): `install.sh opencode` cloned the source to `~/.understand-anything/repo` and linked the nine skills one by one into `~/.agents/skills`, without root; the skills were listed in a session on two test machines. A full scan was not run yet | — |
| Claude Code | Native | Tested 2026-12-08 (Claude Code 2.1.339): marketplace `Egonex-AI/Understand-Anything`, plugin 2.9.8 active; the install skipped the packages of its pnpm or yarn lockfile (see Limitations). A full scan was not run yet | — |
| Codex CLI | Fully Compatible | Documented, not tested: its install script writes the platform's skill folder | — |
| Gemini CLI | Fully Compatible | Documented, not tested: its install script writes the platform's skill folder | — |
| Grok Build | Fully Compatible | Documented, not tested: its install script writes the platform's skill folder | — |

<details>
<summary>Details</summary>

## Key Features
- Nine skills: understand, chat, diff, explain, onboard, domain, knowledge, dashboard, figma
- Graph stored in the project (`.ua/`)

## Limitations
- A full scan uses many tokens
- The Figma skill calls an external API
- Claude Code plugin installs do not install packages from a yarn or pnpm lockfile, so parts of the plugin that need them may not work there (test of 2026-12-08)
- Review the install script before running it: it clones the repository and creates links, and removes only its own links when uninstalling

## Notes
License: MIT. Adopted on 2026-12-06 as part of the base of every profile, invoked on demand: prefer area-level skills (`understand-diff`, `understand-explain`) over full scans; a full `/understand` only for a new or unfamiliar codebase. `.ua/` stays out of Git until there is a stated reason to version it. Scan with SkillSpector before installing.
</details>
