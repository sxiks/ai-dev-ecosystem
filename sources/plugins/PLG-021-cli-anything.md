---
id: PLG-021
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# CLI-Anything

## Summary
Generates a command-line interface and a `SKILL.md` from a program's source code so a coding agent can drive that program from the terminal.

## At a Glance

| | |
|---|---|
| Category | Plugins · Cross-environment plugin · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/HKUDS/CLI-Anything (reviewed at `34f5195`) |
| Documentation | https://github.com/HKUDS/CLI-Anything#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: commands copied to `~/.config/opencode/commands/`; marked experimental (README, OpenCode) | Generation commands; no plugin marketplace |
| Claude Code | Native | Documented, not tested: Claude Code plugin marketplace `HKUDS/CLI-Anything` (README) | — |
| Codex CLI | Adaptable | Documented, not tested: `codex-skill` folder (README, Codex) | Skill-based |
| Gemini CLI | Adaptable | Documented, not tested: generated CLIs are ordinary commands and the generated `SKILL.md` is read from `.gemini/skills/` (PLT-004); the generation commands are not packaged for Gemini CLI | Use of generated CLIs; no generation commands |
| Grok Build | Fully Compatible | Documented, not tested: `cursor-plugin` folder (README, Cursor) | — |

<details>
<summary>Details</summary>

## Key Features
- `/cli-anything <path or repo>`, `:refine`, `:test`, `:validate`, `:list`
- CLI-Hub with community-built CLIs (`cli-hub install <app>`)
- Tested harnesses for GIMP, Blender, LibreOffice, OBS and others

## Limitations
- Needs the program's source code; closed applications give poor results
- Generating a CLI takes many agent steps and plan usage
- Runs commands on the machine: test with copies of files

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: Apache-2.0. Python 3.10 or later. Generated CLIs are agent-written code: review them before use.
</details>
