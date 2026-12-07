---
id: UTL-008
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Claude Code Security Review

## Summary
GitHub Action that uses Claude to review pull requests for security vulnerabilities and comment on them.

## At a Glance

| | |
|---|---|
| Category | Utilities · CI security review · Domain: Cybersecurity |
| Priority | Low |
| Repository | https://github.com/anthropics/claude-code-security-review (reviewed at `0c6a49f`) |
| Documentation | https://github.com/anthropics/claude-code-security-review#readme |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Runs in GitHub Actions, not in the coding platform | — |
| Claude Code | Not Verified | Runs in GitHub Actions, not in the coding platform | — |
| Codex CLI | Not Verified | Runs in GitHub Actions, not in the coding platform | — |
| Gemini CLI | Not Verified | Runs in GitHub Actions, not in the coding platform | — |
| Grok Build | Not Verified | Runs in GitHub Actions, not in the coding platform | — |

<details>
<summary>Details</summary>

## Key Features
- Diff-aware review of pull requests
- False-positive filtering

## Limitations
- Needs a Claude API key as a repository secret
- The source says it is not hardened against prompt injection: trusted pull requests only
- Last commit 2026-02-11

## Evaluation
Selected by comparison in the RPT-005 Iteration 1 review. Community data not measured (T-126).

## Related Resources
PLG-017, SKL-018.

## Notes
License: MIT. Reference: local review is covered by Claude Code's `/security-review`, PLG-017 Security Guidance and SKL-018.
</details>
