---
id: UTL-035
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://pypi.org/project/pip-audit/]
---

# pip-audit

## Summary
Audits Python environments and requirements for packages with known vulnerabilities.

## At a Glance

| | |
|---|---|
| Category | Utilities · Dependency vulnerability scanning · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/pypa/pip-audit |
| Documentation | https://pypi.org/project/pip-audit/ |
| Related ADRs | ADR-015 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `pip-audit` (ADR-015) | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `pip-audit` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `pip-audit` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `pip-audit` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `pip-audit` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- PyPI or OSV service
- `--fix` and CycloneDX SBOM

## Limitations
- Sends package names and versions to PyPI or OSV

## Notes
License: Apache-2.0. Selective on 2026-12-06 (confirmed by the maintainer): Python projects that need `--fix` or an SBOM.
</details>
