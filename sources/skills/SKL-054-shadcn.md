---
id: SKL-054
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md, ADR-010]
---

# shadcn/ui skill

## Summary
Skill that gives the agent project-aware knowledge of shadcn/ui: it reads `components.json`, runs `shadcn info --json` and follows the library's composition rules.

## At a Glance

| | |
|---|---|
| Category | Skills · UI components · Domain: Frontend; UI/UX design |
| Priority | High |
| Repository | https://github.com/shadcn-ui/ui — `skills/shadcn` (reviewed at `4057453`) |
| Documentation | https://ui.shadcn.com/docs/skills |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Needs Node.js for the `shadcn` CLI |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Needs Node.js for the `shadcn` CLI |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Needs Node.js for the `shadcn` CLI |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Needs Node.js for the `shadcn` CLI |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Needs Node.js for the `shadcn` CLI |

<details>
<summary>Details</summary>

## Key Features
- CLI reference (`init`, `add`, `search`, `view`, `docs`, `diff`, `info`, `build`)
- Theming, registry authoring and the MCP server

## Limitations
- Runs `npx shadcn` (npm download on first use)
- Only for projects that use shadcn/ui

## Related Resources
MCP-026, REF-001 (Lucide), SKL-037 (Impeccable).

## Notes
License: MIT. Install with `npx skills add shadcn/ui`.
</details>
