---
id: SKL-047
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# anti-ui-slop (Uizze)

## Summary
Product-specific design contract and a hard finish gate that blocks generic UI before shipping.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design |
| Priority | Medium |
| Repository | https://github.com/uizze/uizze — `skills/anti-ui-slop` (reviewed at `63e3b09`) |
| Documentation | https://github.com/uizze/uizze#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Instructions and two local scripts; no network |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Instructions and two local scripts; no network |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Instructions and two local scripts; no network |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Instructions and two local scripts; no network |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Instructions and two local scripts; no network |

<details>
<summary>Details</summary>

## Key Features
- Design contract and finish gate
- Works without the paid Uizze connector

## Limitations
- Real-product references need the paid connector (SKL-051)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-051 (Uizze connector skills).

## Notes
License: MIT. Bundled scripts make no network calls.
</details>
