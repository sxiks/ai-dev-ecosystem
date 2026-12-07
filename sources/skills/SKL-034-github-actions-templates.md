---
id: SKL-034
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# GitHub Actions Templates (wshobson)

## Summary
GitHub Actions workflows for testing, building and deploying, with reusable workflows and security scanning.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/cicd-automation/skills/github-actions-templates/SKILL.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Patterns: test, build and push image, deploy, matrix build
- Reusable workflows and best practices
- Security scanning and deployment with approvals

## Limitations
- Kubernetes deployment pattern goes beyond what a learning project needs

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (wshobson/agents: 8.1).

## Notes
License: MIT.

</details>
