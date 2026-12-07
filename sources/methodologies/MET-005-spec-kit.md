---
id: MET-005
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Spec Kit

## Summary
GitHub's spec-driven development toolkit: constitution, specify, clarify, plan, tasks and implement, with extensions, presets, workflows and catalogs.

## At a Glance

| | |
|---|---|
| Category | Methodology · Spec-driven framework · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/github/spec-kit (reviewed at `9a5f602`) |
| Documentation | https://github.github.io/spec-kit |
| Related ADRs | ADR-001 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Partially Compatible | Documented, not tested: commands in `.opencode/commands/`; the optional events plugin registers under the OpenCode 1 key `plugin`, and the source says OpenCode 2 was not checked | Commands; events plugin not on OpenCode 2 |
| Claude Code | Fully Compatible | Documented, not tested: `claude` integration (integrations/catalog.json) | — |
| Codex CLI | Fully Compatible | Documented, not tested: skills-based `codex` integration | — |
| Gemini CLI | Fully Compatible | Documented, not tested: `gemini` integration with TOML commands | — |
| Grok Build | Fully Compatible | Documented, not tested: `cursor-agent` integration | — |

<details>
<summary>Details</summary>

## Key Features
- 43 agent integrations
- Bundled bug-fixing and idea-assessment extensions

## Limitations
- Python 3.11 and uv
- Duplicates Superpowers' process

## Evaluation
Selected by comparison in the RPT-005 Iteration 1 review. Community data not measured (T-126).

## Related Resources
MET-004 (OpenSpec).

## Notes
License: MIT. Reference (RPT-005 review, 2026-12-03). Supersedes UTL-003.
</details>
