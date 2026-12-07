---
id: SKL-051
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# Uizze connector skills

## Summary
Uizze skills that use its library of real product screens through a connector or MCP server.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design |
| Priority | Low |
| Repository | https://github.com/uizze/uizze — `skills/ui-design`, `ui-radar`, `image-to-ui`, `uizze-ui` (reviewed at `63e3b09`) |
| Documentation | https://github.com/uizze/uizze#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Full use needs the Uizze connector |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Full use needs the Uizze connector |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Full use needs the Uizze connector |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Full use needs the Uizze connector |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Full use needs the Uizze connector |

<details>
<summary>Details</summary>

## Key Features
- Real product references, fonts and icons

## Limitations
- Depend on a paid Agent Connector; token kept outside the conversation

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-047.

## Notes
License: MIT (skills); the service is commercial. Reference.
</details>
