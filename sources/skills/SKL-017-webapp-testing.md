---
id: SKL-017
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Webapp Testing (Anthropic)

## Summary
Tests local web applications with Playwright: functional checks, UI debugging, screenshots and browser logs.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Frontend |
| Priority | Medium |
| Repository | https://github.com/anthropics/skills — `skills/webapp-testing/SKILL.md` (reviewed at `6e83444`) |
| Documentation | https://github.com/anthropics/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python helper; needs Python and Playwright |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python helper; needs Python and Playwright |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python helper; needs Python and Playwright |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python helper; needs Python and Playwright |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python helper; needs Python and Playwright |

<details>
<summary>Details</summary>

## Key Features
- Decision tree for choosing the approach
- `scripts/with_server.py` starts the local server and runs the test
- Reconnaissance-then-action pattern and best practices

## Limitations
- Requires Python and Playwright installed
- Its helper starts local processes (`subprocess`)

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (anthropics/skills: 7.9).

## Notes
License: Apache 2.0.

</details>
