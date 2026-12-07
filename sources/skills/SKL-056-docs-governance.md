---
id: SKL-056
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# docs-governance (ECC)

## Summary
Routes documentation-governance requests and runs an opt-in, read-only audit of documentation roles, links, ADR indexes and evidence references.

## At a Glance

| | |
|---|---|
| Category | Skills · Documentation organization · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/affaan-m/everything-claude-code — `skills/docs-governance` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/everything-claude-code/tree/main/skills/docs-governance |
| Related ADRs | ADR-010 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Bundled audit scripts are read-only |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Bundled audit scripts are read-only |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Bundled audit scripts are read-only |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Bundled audit scripts are read-only |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | Bundled audit scripts are read-only |

<details>
<summary>Details</summary>

## Key Features
- Audit of links, ADR indexes and evidence references (`scripts/audit-docs.py`)

## Limitations
- Python scripts: review before installing (UTL-006)

## Related Resources
SKL-057.

## Notes
License: MIT.
</details>
