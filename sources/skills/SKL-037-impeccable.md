---
id: SKL-037
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010]
---

# Impeccable

## Summary
Design skill with 23 commands and curated anti-patterns that gives coding agents the vocabulary of a senior designer.

## At a Glance

| | |
|---|---|
| Category | Skills · UI design · Domain: UI/UX design; Frontend |
| Priority | High |
| Repository | https://github.com/pbakaus/impeccable (reviewed at `1b869a1`) |
| Documentation | https://impeccable.style |
| Related ADRs | ADR-010 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Skill, commands and a local live-preview server; design hook on supported platforms |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Skill, commands and a local live-preview server; design hook on supported platforms |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Skill, commands and a local live-preview server; design hook on supported platforms |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Skill, commands and a local live-preview server; design hook on supported platforms |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Skill, commands and a local live-preview server; design hook on supported platforms |

<details>
<summary>Details</summary>

## Key Features
- `/impeccable init`, `shape`, `critique`, `polish`, `audit` and more
- Writes PRODUCT.md and DESIGN.md
- Live mode serves a script from `localhost` only

## Limitations
- Bundled scripts: review before installing (SkillSpector, UTL-006)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
SKL-013 (frontend-design, kept by the maintainer's decision of 2026-12-03).

## Notes
License: Apache-2.0; builds on Anthropic's frontend-design skill (NOTICE.md).
</details>
