---
id: UTL-032
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/projectdiscovery/nuclei]
---

# Nuclei

## Summary
Template-based vulnerability scanner for known CVEs, misconfigurations and exposures.

## At a Glance

| | |
|---|---|
| Category | Utilities · Dynamic security testing · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/projectdiscovery/nuclei |
| Documentation | https://github.com/projectdiscovery/nuclei |
| Related ADRs | ADR-015 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `nuclei` (ADR-015) | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `nuclei` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `nuclei` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `nuclei` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `nuclei` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- Community YAML templates
- Go binary or Docker

## Limitations
- Template updates download from GitHub
- Optional cloud tier not used

## Notes
License: MIT. Selective on 2026-12-06: complementary scans of the maintainer's own apps after ZAP.
</details>
