---
id: UTL-034
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-010-new-sources.md, https://google.github.io/osv-scanner/]
---

# OSV-Scanner

## Summary
Checks project dependencies in many ecosystems against the OSV vulnerability database, with an offline mode.

## At a Glance

| | |
|---|---|
| Category | Utilities · Dependency vulnerability scanning · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/google/osv-scanner |
| Documentation | https://google.github.io/osv-scanner/ |
| Related ADRs | ADR-015 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested on GPU workstation profile, 2026-12-08: osv-scanner 2.7.1 run from the terminal on the scratch project — `osv-scanner scan source -r .` reported the known vulnerabilities of the pinned `requests 2.19.0` and of its `urllib3` dependency; a run started by the agent was not tested. Command-line tool independent of the platform; the agent runs `osv-scanner` (ADR-015) | — |
| Claude Code | Fully Compatible | Tested on GPU workstation profile, 2026-12-08: osv-scanner 2.7.1 run from the terminal on the scratch project — `osv-scanner scan source -r .` reported the known vulnerabilities of the pinned `requests 2.19.0` and of its `urllib3` dependency; a run started by the agent was not tested. Command-line tool independent of the platform; the agent runs `osv-scanner` (ADR-015) | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `osv-scanner` (ADR-015) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `osv-scanner` (ADR-015) | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool independent of the platform; the agent runs `osv-scanner` (ADR-015) | — |

<details>
<summary>Details</summary>

## Key Features
- 11+ ecosystems, 19+ lockfile types
- Offline mode with a local database
- License checks

## Limitations
- Default mode queries OSV.dev: use offline mode for private repositories

## Notes
License: Apache-2.0. Adopted on 2026-12-06 (confirmed by the maintainer) as the dependency check of every domain; offline mode for private repositories.
</details>
