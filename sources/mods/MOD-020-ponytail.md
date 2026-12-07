---
id: MOD-020
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# Ponytail

## Summary
Minimalism ruleset injected every turn so coding agents justify each line before writing it, with lite, full and ultra levels.

## At a Glance

| | |
|---|---|
| Category | Mods · Cross-environment behavior mod · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/DietrichGebert/ponytail (reviewed at `ebd8654`) |
| Documentation | https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: one default export serves the OpenCode 1 and 2 plugin APIs; `plugins` key (INSTALL.md, OpenCode) | Levels and `/ponytail` commands; no band |
| Claude Code | Native | Documented, not tested: Claude Code plugin with a band above the prompt (INSTALL.md; needs Claude Code 2.1.290 or later) | — |
| Codex CLI | Fully Compatible | Documented, not tested: Codex plugin marketplace (INSTALL.md) | No band |
| Gemini CLI | Fully Compatible | Documented, not tested: Gemini CLI extension (`gemini-extension.json`) | No band |
| Grok Build | Adaptable | Documented, not tested: Cursor hooks and rules file (INSTALL.md) | Instruction-only when used as rules |

<details>
<summary>Details</summary>

## Key Features
- Six rules and six skills; `/ponytail lite|full|ultra|off`, `/ponytail-review`
- Marks each shortcut with a `ponytail:` comment naming its upgrade path
- MCP server `ponytail-mcp`

## Limitations
- Overlaps with SKL-001 Karpathy guidelines (simplicity first)
- Hooks need `node` on the non-interactive PATH

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-001 (Karpathy guidelines).

## Notes
License: MIT. Selective: use one minimalism ruleset per session, Ponytail or SKL-001, not both (maintainer request of 2026-12-03).
</details>
