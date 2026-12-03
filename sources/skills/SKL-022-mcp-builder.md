---
id: SKL-022
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# MCP Builder (Anthropic)

## Summary
Guide to building MCP servers in Python (FastMCP) or TypeScript: research, implementation, review and evaluations.

## Repository
https://github.com/anthropics/skills — `skills/mcp-builder/SKILL.md` (reviewed at `6e83444`)

## Official Documentation
https://github.com/anthropics/skills#readme

## Category
Skills · Domain: AI engineering

## Priority
Medium

## Purpose
Guide to building MCP servers in Python (FastMCP) or TypeScript: research, implementation, review and evaluations.

## Key Features
- Four phases: research and planning, implementation, review and test, evaluations
- Documentation library loaded by phase
- Language-specific implementation guides

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references; optional evaluation script |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; optional evaluation script |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references; optional evaluation script |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references; optional evaluation script |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references; optional evaluation script |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Optional evaluation script (`scripts/evaluation.py`) calls the Anthropic API and needs an API key; the build guidance does not depend on it

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (anthropics/skills: 7.9).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: Apache 2.0; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
