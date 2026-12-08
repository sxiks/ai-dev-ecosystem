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
| OpenCode | Partially Compatible | Tested on GPU workstation profile, 2026-12-08: OpenCode 2.4.5, Understand Anything 2.9.8 through `install.sh opencode` — the skill's deterministic scripts ran (scan, batching, structure extraction, merge, fingerprints) and the graph was written (5 nodes, 3 edges), but the named analysis agents (file-analyzer, assemble-reviewer, architecture-analyzer, tour-builder) are not installed for OpenCode, so the main agent (Nemotron 3.5 Super VL) wrote the summaries, layers and tour itself. With Gemini 3.5 Flash-Lite the run took about 10 minutes and ended without a graph while reporting success | Lost: the named analysis agents and the dashboard |
| Claude Code | Native | Tested on GPU workstation profile, 2026-12-08: Claude Code 2.1.339, Understand Anything 2.9.8 from the marketplace — full pipeline with its subagents (project-scanner, file-analyzer, assemble-reviewer, architecture-analyzer, tour-builder, code-lesson-writer) in about 4 minutes: 5 nodes, 5 edges, code lessons, dashboard on a local port. Needs pnpm 10 or later on the machine, which the plugin install does not provide | — |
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
- Needs Node.js 22 or later and pnpm 10 or later; the plugin builds its core package on first use. Claude Code plugin installs do not install packages from a yarn or pnpm lockfile, and without pnpm the scripts cannot run (test of 2026-12-08)
- When pnpm was missing, an agent installed it globally and built the plugin on its own: install pnpm beforehand (Homebrew) and keep shell permissions on ask
- Check `.ua/knowledge-graph.json` after a run: a weak model reported success without writing it
- The dashboard keeps running in the background after the run until its process is stopped
- The planted fake token stayed out of the Claude Code graph; the OpenCode run repeated it in its answer
- Review the install script before running it: it clones the repository and creates links, and removes only its own links when uninstalling

## Notes
License: MIT. Adopted on 2026-12-06 as part of the base of every profile, invoked on demand: prefer area-level skills (`understand-diff`, `understand-explain`) over full scans; a full `/understand` only for a new or unfamiliar codebase. `.ua/` stays out of Git until there is a stated reason to version it. Scan with SkillSpector before installing.
</details>
