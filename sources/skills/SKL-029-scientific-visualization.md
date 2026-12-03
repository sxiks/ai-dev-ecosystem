---
id: SKL-029
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Scientific Visualization (K-Dense)

## Summary
Truthful, accessible figures with Matplotlib, Seaborn or Plotly: honest encoding, accessibility and explicit export.

## Repository
https://github.com/K-Dense-AI/scientific-agent-skills — `skills/scientific-visualization/SKILL.md` (reviewed at `4c84072`)

## Official Documentation
https://github.com/K-Dense-AI/scientific-agent-skills#readme

## Category
Skills · Domain: Data analysis

## Priority
Medium

## Purpose
Truthful, accessible figures with Matplotlib, Seaborn or Plotly: honest encoding, accessibility and explicit export.

## Key Features
- Non-negotiable guardrails: never alter, hide or invent data
- Six-step workflow from evidence to review
- Bundled tools to audit palettes and image metadata

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled Python tools (palette audit, export, metadata) |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled Python tools (palette audit, export, metadata) |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled Python tools (palette audit, export, metadata) |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled Python tools (palette audit, export, metadata) |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled Python tools (palette audit, export, metadata) |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Oriented to publication figures; dashboards are out of scope

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (K-Dense-AI/scientific-agent-skills: 7.5).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: MIT; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
