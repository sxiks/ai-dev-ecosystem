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

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: AI engineering |
| Priority | Medium |
| Repository | https://github.com/anthropics/skills — `skills/mcp-builder/SKILL.md` (reviewed at `6e83444`) |
| Documentation | https://github.com/anthropics/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references; optional evaluation script |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; optional evaluation script |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references; optional evaluation script |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references; optional evaluation script |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references; optional evaluation script |

<details>
<summary>Details</summary>

## Key Features
- Four phases: research and planning, implementation, review and test, evaluations
- Documentation library loaded by phase
- Language-specific implementation guides

## Limitations
- Optional evaluation script (`scripts/evaluation.py`) calls the Anthropic API and needs an API key; the build guidance does not depend on it

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (anthropics/skills: 7.9).

## Notes
License: Apache 2.0.

</details>
