---
id: AGT-031
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# Doc Updater (ECC)

## Summary
Documentation and codemap specialist that updates READMEs, guides and `docs/CODEMAPS/`.

## At a Glance

| | |
|---|---|
| Category | Agents · Documentation · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/affaan-m/everything-claude-code — `agents/doc-updater.md` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/everything-claude-code/tree/main/agents |
| Related ADRs | ADR-008 |
| Invocation | both (ADR-019) |
| Model assignment | C: helper · B: docs (ADR-020) |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: converted to `.opencode/agents/<name>.md` with OpenCode 2 fields (PLT-001) | Tool allowlist mapped to `permissions` |
| Claude Code | Native | Documented, not tested: Claude Code agent format of the source | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a TOML agent in `.codex/agents/` (PLT-003) | Tool allowlist not honored |
| Gemini CLI | Adaptable | Documented, not tested: Markdown subagent in `.gemini/agents/` (PLT-004) | Tool allowlist not carried over |
| Grok Build | Adaptable | Documented, not tested: Cursor reads `.claude/agents/` (PLT-005) | Tool allowlist not honored |

<details>
<summary>Details</summary>

## Key Features
- Backs `/update-docs` and `/update-codemaps`

## Limitations
- Declared as proactive and with write tools: run it only on request, with review

## Notes
License: MIT. Selective: on request and with review.
</details>
