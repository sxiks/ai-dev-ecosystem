---
id: AGT-028
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-002-agents.md, docs/reviews/RPT-002-architecture-review.md, ADR-008, ADR-009, ADR-012]
---

# Mobile Developer (wshobson)

## Summary
Mobile agent for React Native, Flutter and native integrations: architecture, offline sync, performance and app store delivery.

## Repository
https://github.com/wshobson/agents — `plugins/frontend-mobile-development/agents/mobile-developer.md` (reviewed at `e66c24f`)

## Official Documentation
https://github.com/wshobson/agents#readme

## Category
Agents · Domain: Mobile

## Priority
Low

## Purpose
Build mobile applications.

## Key Features
- Cross-platform development with React Native and Flutter
- Native integrations, architecture patterns and data synchronization
- Testing, deployment and security

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: the source's OpenCode adapter generates `.opencode/agents/` and translates `tools:` into a `permission:` block (`docs/harnesses.md`, `tools/adapters/opencode.py`); OpenCode 2 reads that field as deprecated, so the setup automation writes `permissions` instead (ADR-012) | Model alias mapped by the adapter |
| Claude Code | Native | Documented, not tested: written in the Claude Code plugin format | — |
| Codex CLI | Adaptable | Documented, not tested: the Codex adapter generates TOML agents (`docs/harnesses.md`) | Tool allowlist dropped; read-only heuristic |
| Gemini CLI | Not Verified | — | — |
| Cursor | Adaptable | Documented, not tested: Cursor reads the source agents (`docs/harnesses.md`) | Tool allowlist not honored |

## Adapter Requirements
OpenCode: `.opencode/agents/<name>.md`, front matter mapped and `tools:` converted to `permission:`. Codex CLI: TOML agent. Cursor: source agent read as is. The source's adapters (`tools/adapters/`) are the reference for the adapter files of T-125 (ADR-007). Lost functionality: tool allowlist on Codex CLI and Cursor.

## Advantages
- Selected by full-text comparison with the alternatives for its role (RPT-002 architecture review)
- Works on its own, without depending on other agents or a framework (ADR-008, section 3)

## Limitations
- The same file exists in two plugins of the source; this path is the canonical one used here

## Evaluation
Not scored individually: agents were selected by full-text comparison, and the KES was calculated per source in the RPT-002 architecture review (wshobson/agents: 8.1).

## Related ADRs
ADR-008, ADR-009, ADR-012

## Related Resources
AGT-019

## Last Review
2026-12-03

## Notes
License: MIT; keep the source's license and notices (ADR-008). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
