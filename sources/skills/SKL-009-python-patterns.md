---
id: SKL-009
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-002, ADR-009, ADR-010]
---

# Python Patterns (ECC)

## Summary
Pythonic idioms, PEP 8, type hints and error handling for maintainable Python code.

## Repository
https://github.com/affaan-m/ECC — `skills/python-patterns/SKILL.md` (reviewed at `4adeee67`)

## Official Documentation
https://github.com/affaan-m/ECC#readme

## Category
Skills · Domain: Backend

## Priority
High

## Purpose
Pythonic idioms, PEP 8, type hints and error handling for maintainable Python code.

## Key Features
- Core principles: readability, explicit over implicit, EAFP
- Type hints, aliases, generics and protocol-based duck typing
- Specific exception handling and error patterns

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Long reference (about 2,100 words) loaded when the skill is used

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (ECC: 8/10, historical value from RPT-001).

## Related ADRs
ADR-002, ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: MIT; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
