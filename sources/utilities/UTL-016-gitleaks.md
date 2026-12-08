---
id: UTL-016
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md, ADR-015]
---

# Gitleaks

## Summary
Scanner for secrets in files and Git history. Gives diagnostics from the command line on every platform (ADR-015).

## At a Glance

| | |
|---|---|
| Category | Utilities · Command-line check · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/gitleaks/gitleaks (reviewed at `5f6ec56`) |
| Documentation | https://github.com/gitleaks/gitleaks#readme |
| Related ADRs | ADR-015 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested on GPU workstation profile, 2026-12-08: gitleaks 8.30.1 run from the terminal on the scratch project — `gitleaks dir .` reported the planted fake token (1 leak); a run started by the agent was not tested. Command-line tool independent of the platform; the agent runs `gitleaks dir . (or gitleaks git)` (ADR-015) | — |
| Claude Code | Fully Compatible | Tested on GPU workstation profile, 2026-12-08: gitleaks 8.30.1 run from the terminal on the scratch project — `gitleaks dir .` reported the planted fake token (1 leak); a run started by the agent was not tested. Command-line tool independent of the platform; the agent runs `gitleaks dir . (or gitleaks git)` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `gitleaks dir . (or gitleaks git)` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `gitleaks dir . (or gitleaks git)` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `gitleaks dir . (or gitleaks git)` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- `gitleaks dir . (or gitleaks git)`

## Limitations
- Reports findings; never sends them anywhere

## Evaluation
Selected in the RPT-005 Iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT.
</details>
