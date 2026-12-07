---
id: SKL-019
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Security Threat Model (OpenAI)

## Summary
Repository-grounded threat modeling: trust boundaries, assets, attacker capabilities, abuse paths and mitigations, written as Markdown.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/openai/skills — `skills/.curated/security-threat-model/SKILL.md` (reviewed at `49f948f`) |
| Documentation | https://github.com/openai/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions plus references; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions plus references; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions plus references; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions plus references; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions plus references; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Eight-step workflow from system model to a final quality check
- Explicit likelihood and impact reasoning
- Validates service context and assumptions with the user

## Limitations
- Runs only when explicitly asked for a threat model
- Ships Codex metadata (`agents/`) that other platforms ignore

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (openai/skills: 6.6).

## Notes
License: Apache 2.0.

</details>
