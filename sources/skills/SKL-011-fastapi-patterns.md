---
id: SKL-011
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-002, ADR-009, ADR-010]
---

# FastAPI Patterns (ECC)

## Summary
FastAPI project structure, Pydantic v2 schemas, dependency injection, service layer and testing with httpx and pytest.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Backend |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `skills/fastapi-patterns/SKILL.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Project structure, app factory and lifespan, settings with pydantic-settings
- Pydantic v2 schemas, dependency injection, router and endpoint design
- Service layer, testing with httpx and pytest, anti-patterns

## Limitations
- Specific to FastAPI

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (ECC: 8/10, historical value from RPT-001).

## Notes
License: MIT.

</details>
