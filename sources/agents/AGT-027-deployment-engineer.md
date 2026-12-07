---
id: AGT-027
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-008, ADR-009, ADR-012]
---

# Deployment Engineer (wshobson)

## Summary
DevOps agent: CI/CD pipelines, GitOps, containers, deployment strategies, security and observability.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/cicd-automation/agents/deployment-engineer.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents#readme |
| Related ADRs | ADR-008, ADR-009, ADR-012 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: build (ADR-020) |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source's OpenCode adapter generates `.opencode/agents/` and translates `tools:` into a `permission:` block (`docs/harnesses.md`, `tools/adapters/opencode.py`); OpenCode 2 reads that field as deprecated, so the setup automation writes `permissions` instead (ADR-012) | Model alias mapped by the adapter |
| Claude Code | Native | Documented, not tested: written in the Claude Code plugin format | — |
| Codex CLI | Adaptable | Documented, not tested: the Codex adapter generates TOML agents (`docs/harnesses.md`) | Tool allowlist dropped; read-only heuristic |
| Gemini CLI | Adaptable | Documented, not tested: Gemini CLI reads subagents from `.gemini/agents/` as Markdown with YAML front matter (PLT-004); front matter mapped to Gemini CLI fields | Claude Code tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads the source agents (`docs/harnesses.md`) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Purpose
Build and improve CI/CD pipelines and deployments.

## Key Features
- CI/CD platforms (for example GitHub Actions) and GitOps
- Containers and Kubernetes deployment patterns
- Progressive delivery and zero-downtime deployments; security and observability

## Adapter Requirements
OpenCode: `.opencode/agents/<name>.md`, front matter mapped and `tools:` converted to `permission:`. Codex CLI: TOML agent. Cursor: source agent read as is. The source's adapters (`tools/adapters/`) are the reference for the adapter files of T-125 (ADR-007). Lost functionality: tool allowlist on Codex CLI and Cursor.

## Limitations
- The same file exists in four plugins of the source; this path is the canonical one used here
- Pins `model: haiku`

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (wshobson/agents: 8.1).

## Related Resources
AGT-004

## Notes
License: MIT. Reference pattern recorded in the review: wshobson `deploy-with-verification` (verifies the live system before reporting success).

</details>
