---
id: UTL-006
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# SkillSpector

## Summary
Security scanner that checks agent skills for vulnerabilities, malicious patterns, prompt injection and data exfiltration before they are installed.

## At a Glance

| | |
|---|---|
| Category | Utilities · Security scanner · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/NVIDIA/SkillSpector (reviewed at `e71ddcf`) |
| Documentation | https://docs.nvidia.com/skills/scanning-agent-skills |
| Related ADRs | ADR-010, ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: OpenCode tool and `/skillspector` command (docs/OPENCODE_EXTENSION.md) | Static scan with `--no-llm`; optional LLM stage |
| Claude Code | Fully Compatible | Documented, not tested: standalone CLI that scans skills for any platform (README) | Static scan with `--no-llm`; optional LLM stage |
| Codex CLI | Fully Compatible | Documented, not tested: standalone CLI that scans skills for any platform (README) | Static scan with `--no-llm`; optional LLM stage |
| Gemini CLI | Fully Compatible | Documented, not tested: standalone CLI that scans skills for any platform (README) | Static scan with `--no-llm`; optional LLM stage |
| Grok Build | Fully Compatible | Documented, not tested: standalone CLI that scans skills for any platform (README) | Static scan with `--no-llm`; optional LLM stage |

<details>
<summary>Details</summary>

## Key Features
- Static analysis plus optional LLM semantic stage
- Output: terminal, JSON, Markdown, SARIF
- Scans repositories, URLs, zip files and directories; MCP server extra

## Limitations
- The LLM stage sends the skill to the configured provider: use `--no-llm` unless approved

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
ADR-010 and ADR-011 review rules.

## Notes
License: Apache-2.0. Run before installing any skill or plugin (ADR-010, ADR-011).
</details>
