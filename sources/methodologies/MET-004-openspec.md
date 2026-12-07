---
id: MET-004
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# OpenSpec

## Summary
Light spec-driven framework: each change has a proposal, delta specs, design and tasks, and archiving merges the deltas into living specifications.

## At a Glance

| | |
|---|---|
| Category | Methodology · Spec-driven framework · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/Fission-AI/OpenSpec (reviewed at `7413e41`) |
| Documentation | https://github.com/Fission-AI/OpenSpec/tree/main/docs |
| Related ADRs | ADR-001 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: `.opencode/skills/openspec-*` and `.opencode/commands/opsx-<id>.md` (docs/supported-tools.md) | — |
| Claude Code | Fully Compatible | Documented, not tested: `.claude/skills` and `.claude/commands/opsx/` (docs/supported-tools.md) | — |
| Codex CLI | Adaptable | Documented, not tested: skills only, `$openspec-<skill>` (docs/supported-tools.md) | No custom commands |
| Gemini CLI | Fully Compatible | Documented, not tested: `.gemini/skills` and TOML commands (docs/supported-tools.md) | — |
| Grok Build | Fully Compatible | Documented, not tested: `.cursor/skills` and `.cursor/commands` (docs/supported-tools.md) | — |

<details>
<summary>Details</summary>

## Key Features
- `/opsx:explore`, `propose`, `apply-change`, `archive-change`
- Living specifications in `openspec/specs/`; changes in `openspec/changes/`
- Built for existing codebases

## Limitations
- Anonymous telemetry on by default: set `OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1`
- Node 22.20 or later
- Overlaps with Superpowers' per-task specs: use only where a project needs living specifications

## Evaluation
Selected by comparison in the RPT-005 Iteration 1 review. Community data not measured (T-126).

## Related Resources
MET-001 (spec-driven development), ECO-002 (Superpowers).

## Notes
License: MIT. Selective (RPT-005 review, 2026-12-03).
</details>
