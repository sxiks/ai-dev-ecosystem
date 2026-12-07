---
id: SKL-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010, "https://github.com/multica-ai/andrej-karpathy-skills"]
---

# Karpathy Skills (Multica Collection)

## Summary
One skill, `karpathy-guidelines`: behavioral guidelines for coding agents (think before coding, keep it simple, make surgical changes, define verifiable goals).

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/multica-ai/andrej-karpathy-skills — `skills/karpathy-guidelines/SKILL.md` (reviewed at `2c60614`) |
| Documentation | https://github.com/multica-ai/andrej-karpathy-skills |
| Related ADRs | ADR-001, ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). Ratings declared before ADR-005, without evidence, are kept in the Notes.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

<details>
<summary>Details</summary>

## Purpose
Reduce common coding-agent mistakes: hidden assumptions, overcomplication, unrelated edits and unverifiable goals.

## Key Features
- Think before coding: state assumptions, present interpretations, ask when unclear
- Simplicity first and surgical changes
- Goal-driven execution with verifiable success criteria
- Short (about 370 words), plain instructions, no scripts

## Advantages
- High adaptability across platforms
- Clear structured reasoning patterns
- Useful for learning AI engineering workflows

## Limitations
- Biased toward caution over speed; the source says to use judgment on trivial tasks
- No commits since 2026-04-20

## Knowledge Extraction Score
RPT-003 architecture review: 6.7 (source KES). Historical value recorded before the KES method: 9/10.

## Architectural Role
Core skill library

## Recommended Usage
Use as base template for creating custom skills

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved for integration

## Related Resources
RPT-001, RPT-003

## Notes
Primary source for skill pattern design. License: MIT, declared in the README and in `plugin.json`; the repository has no separate LICENSE file (checked at `2c60614`, 2026-04-20; RPT-010). Valid evidence under the license rule of ADR-010 (2026-12-06). Declared compatibility before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.

</details>
