---
id: PLT-007
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# goose

## Summary
Desktop and command-line coding agent built on reusable Rust components, part of the Agentic AI Foundation.

## At a Glance

| | |
|---|---|
| Category | Platforms · Alternative coding agent · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/block/goose (reviewed at `52b3d71`) |
| Documentation | https://github.com/block/goose#readme |
| Related ADRs | ADR-005, ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Alternative platform, reference only | — |
| Claude Code | Not Verified | Alternative platform, reference only | — |
| Codex CLI | Not Verified | Alternative platform, reference only | — |
| Gemini CLI | Not Verified | Alternative platform, reference only | — |
| Grok Build | Not Verified | Alternative platform, reference only | — |

<details>
<summary>Details</summary>

## Key Features
- MCP, ACP, local models through Ollama

## Limitations
- Reference only

## Notes
License: Apache-2.0.
</details>
