---
id: UTL-031
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://www.zaproxy.org/docs/docker/]
---

# ZAP (Zed Attack Proxy)

## Summary
Open-source dynamic application security testing (DAST) scanner; main tool for testing running web apps.

## At a Glance

| | |
|---|---|
| Category | Utilities · Dynamic security testing · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/zaproxy/zaproxy |
| Documentation | https://www.zaproxy.org/docs/docker/ |
| Related ADRs | ADR-015 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `zap-baseline.py` (ADR-015) | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `zap-baseline.py` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `zap-baseline.py` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `zap-baseline.py` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `zap-baseline.py` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- Baseline scan (passive) and Full scan (active)
- YAML Automation Framework
- Docker images and GitHub Actions

## Limitations
- Active scans only against apps the maintainer owns
- Reports can contain sensitive data
- Practical coverage not validated yet (Phase 8)

## Notes
License: Apache-2.0 (ZAP by Checkmarx, community governed). Adopted on 2026-12-06 as the main DAST tool.
</details>
