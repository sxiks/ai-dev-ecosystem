---
id: ECO-002
kind: component
research_status: reviewed
decision: adopted
evidence:
  - "research/reports/RPT-001-ecosystems.md"
  - "docs/reviews/RPT-001-architecture-review.md"
  - "docs/decisions/ADR-001-primary-ecosystem.md"
  - "ADR-012"
---

# Superpowers

## Summary
Modular AI development ecosystem designed for structured agent workflows, reproducibility and cross-platform compatibility.

## At a Glance

| | |
|---|---|
| Category | Ecosystem |
| Priority | Critical |
| Repository | https://github.com/obra/superpowers |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-001, ADR-012 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Fully Compatible | Tested 2026-12-08 (OpenCode 2.4.5): `superpowers@git+https://github.com/obra/superpowers.git` in the `plugins` list of `opencode.json`; the 16 skills were listed in a session on two test machines. Round 1 (Tested on GPU workstation profile, 2026-12-08): the `brainstorming` skill triggered on its own from a design request; round 2 (Tested on light laptop profile, 2026-12-08): the same with Gemini 3.5 Flash-Lite. OpenCode 2 needs OpenCode 2.0.4 or later and Superpowers v6.4.1 or later (`.opencode/INSTALL.md`, `docs/README.opencode.md`; ADR-012) | High |
| Claude Code | Native | Tested 2026-12-08 (Claude Code 2.1.339): `/plugin install superpowers@claude-plugins-official`, version 7.0.2 active on two test machines. Round 1 (Tested on GPU workstation profile, 2026-12-08): `Skill(superpowers:brainstorming)` triggered on its own from a design request. Round 2 (Tested on light laptop profile, 2026-12-08): the agent ran a design-first dialogue, but the transcript did not show the skill call, so triggering is not confirmed there | — |
| Codex CLI | Fully Compatible | Documented, not tested: official Codex plugin marketplace (README) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: Gemini CLI extension (`gemini-extension.json`, README) | — |
| Grok Build | Fully Compatible | Documented, not tested: Cursor plugin marketplace (`.cursor-plugin`, README) | — |

<details>
<summary>Details</summary>

## Purpose
Primary methodological foundation for AI workflow architecture in this project.

## Key Features
- Modular agent system
- Structured workflows
- Cross-platform compatibility
- Reproducible execution patterns
- Tool-agnostic design

## Advantages
- Strong architectural consistency
- High portability
- Active development
- Clear separation of concerns

## Limitations
- Learning curve moderate
- Requires structured adoption

## Knowledge Extraction Score
10/10

## Architectural Role
Primary ecosystem foundation

## Recommended Usage
Base framework for all agent and workflow design

## Adoption Decision
Fully adopted as core ecosystem

## Related Resources
RPT-001

## Notes
All other ecosystems must align conceptually with this system.

</details>
