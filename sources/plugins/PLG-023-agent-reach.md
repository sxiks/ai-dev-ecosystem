---
id: PLG-023
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# Agent-Reach (Panniantong)

## Summary
Command-line tool that lets an agent search and read X, Reddit, YouTube and other platforms through the user's own logins.

## At a Glance

| | |
|---|---|
| Category | Plugins · Web access tool · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/Panniantong/Agent-Reach (reviewed at `8d9ecc1`) |
| Documentation | https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Not listed by the source | — |
| Claude Code | Adaptable | Documented, not tested: works with any CLI agent through its `agent-reach` command | — |
| Codex CLI | Adaptable | Documented, not tested: works with any CLI agent through its `agent-reach` command | — |
| Gemini CLI | Not Verified | Not listed by the source | — |
| Grok Build | Not Verified | Not listed by the source | — |

<details>
<summary>Details</summary>

## Key Features
- Search and read social platforms and video subtitles

## Limitations
- Uses the user's platform sessions; scraping can break platform terms
- Main sponsor is a residential proxy provider

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
PLG-022 (AgentReach, the tool chosen for this name).

## Notes
License: MIT. Reference only, recorded at the maintainer's request (2026-12-03).
</details>
