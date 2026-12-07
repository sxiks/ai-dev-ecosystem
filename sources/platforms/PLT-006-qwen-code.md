---
id: PLT-006
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Qwen Code

## Summary
Open-source terminal coding agent from the Qwen team that works with any provider and with local models.

## At a Glance

| | |
|---|---|
| Category | Platforms · Alternative coding agent · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/QwenLM/qwen-code (reviewed at `51b6fe3d`) |
| Documentation | https://github.com/QwenLM/qwen-code#readme |
| Related ADRs | ADR-005, ADR-006 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Alternative platform, not a target (ADR-005): it runs its own components | Equivalent components of the target platform |
| Claude Code | Platform-Specific | Alternative platform, not a target (ADR-005): it runs its own components | Equivalent components of the target platform |
| Codex CLI | Platform-Specific | Alternative platform, not a target (ADR-005): it runs its own components | Equivalent components of the target platform |
| Gemini CLI | Platform-Specific | Alternative platform, not a target (ADR-005): it runs its own components | Equivalent components of the target platform |
| Grok Build | Platform-Specific | Alternative platform, not a target (ADR-005): it runs its own components | Equivalent components of the target platform |

<details>
<summary>Details</summary>

## Key Features
- OpenAI, Anthropic, Gemini and Qwen APIs, third-party providers and local models (Ollama, vLLM)
- Skills, subagents, MCP, AGENTS.md, ACP

## Limitations
- Its daemon listens on loopback without authentication by default: set a bearer token before use on any shared machine

## Notes
License: Apache-2.0. Selective: free alternative with local models (ADR-006) or free tiers, mainly for a light laptop; not a target platform (ADR-005 unchanged).
</details>
