---
id: AGT-016
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-008, ADR-012]
---

# Debugger (wshobson, incident-response)

## Summary
Root cause analysis agent: hypotheses, code path tracing, git bisect, dependency analysis and structured findings.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Backend (cross-domain role) |
| Priority | Medium |
| Repository | https://github.com/wshobson/agents — `plugins/incident-response/agents/debugger.md` (reviewed at `e66c24f`) |
| Documentation | https://github.com/wshobson/agents#readme |
| Related ADRs | ADR-008, ADR-012 |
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
Find the exact cause of a bug before fixing it.

## Key Features
- Eight-step response approach from hypotheses to documented findings
- Git bisect to identify the introducing commit
- Fix strategies with trade-offs (quick fix versus proper fix)

## Adapter Requirements
OpenCode: `.opencode/agents/<name>.md`, front matter mapped and `tools:` converted to `permission:`. Codex CLI: TOML agent. Cursor: source agent read as is. The source's adapters (`tools/adapters/`) are the reference for the adapter files of T-125 (ADR-007). Lost functionality: tool allowlist on Codex CLI and Cursor.

## Limitations
- Short prompt; behavior depends on the model
- Overlaps with Superpowers `systematic-debugging` inside the Superpowers workflow (ADR-008)
- The source has other agents named `debugger` in four plugins; this file is the `incident-response` one

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (wshobson/agents: 8.1).

## Related Resources
—

## Notes
License: MIT. Alternative recorded in the review: davepoon's `debugger`.

</details>
