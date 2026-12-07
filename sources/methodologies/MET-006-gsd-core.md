---
id: MET-006
kind: component
research_status: reviewed
decision: reference
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# GSD Core

## Summary
Context-engineering and spec-driven framework that drives coding agents through a discuss, plan, execute, verify and ship loop.

## At a Glance

| | |
|---|---|
| Category | Methodology · Orchestration framework · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/open-gsd/gsd-core (reviewed at `863b597`) |
| Documentation | https://github.com/open-gsd/gsd-core/tree/main/docs |
| Related ADRs | ADR-001 |
| Last review | 2026-12-07 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: one runtime for OpenCode 1 and 2 (docs/ARCHITECTURE.md; docs/how-to/upgrade-opencode-1-to-2.md) | No lifecycle hooks; guards run through its plugin |
| Claude Code | Native | Documented, not tested: native format (docs/how-to/install-on-your-runtime.md) | — |
| Codex CLI | Fully Compatible | Documented, not tested: installer target | — |
| Gemini CLI | Not Verified | Not listed as a target (Antigravity is) | — |
| Grok Build | Fully Compatible | Documented, not tested: installer target | — |

<details>
<summary>Details</summary>

## Key Features
- Parallel execution waves with fresh contexts
- Guards against prompt injection and edits without reading

## Limitations
- Commits each task and its planning files by default (`commit_docs: true`), against the project's rule of no commits without approval
- Node 24 or later; 113 MB
- Duplicates Superpowers' process end to end

## Evaluation
Selected by comparison in the RPT-005 Iteration 1 review. Community data not measured (T-126).

## Related Resources
ECO-002 (Superpowers).

## Notes
License: MIT. Reference (RPT-005 review, 2026-12-03). Checked 2026-12-07: the earlier repository `gsd-build/get-shit-done` (also published as `glittercowboy/get-shit-done`, last commit `bdcaab2`, 2026-05-31) is archived and redirects to `open-gsd/gsd-core`. Its 33 agents are not usable on their own: they are launched by the `/gsd-…` commands and read and write the `.planning/` files, and some commit each change. Installing GSD means installing `gsd-core` with its own installer, not copying its agent files.
</details>
