---
id: LSP-006
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/supabase-community/postgres-language-server]
---

# Postgres Language Server

## Summary
Language server and CLI for PostgreSQL SQL, built on PostgreSQL's own parser.

## At a Glance

| | |
|---|---|
| Category | Language servers · PostgreSQL · Domain: Data engineering |
| Priority | Medium |
| Repository | https://github.com/supabase-community/postgres-language-server |
| Documentation | https://github.com/supabase-community/postgres-language-server |
| Related ADRs | ADR-015 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: no built-in language server support; the agent runs the CLI check (ADR-015) | Diagnostics from the command line; no navigation |
| Claude Code | Adaptable | Documented, not tested: a plugin `lspServers` entry is possible; not provided by PLG-024 | Command-line diagnostics until configured |
| Codex CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs the CLI check (ADR-015) | Diagnostics from the command line; no navigation |
| Gemini CLI | Adaptable | Documented, not tested: no built-in language server support; the agent runs the CLI check (ADR-015) | Diagnostics from the command line; no navigation |
| Grok Build | Fully Compatible | Documented, not tested: editor extension available for Cursor | — |

<details>
<summary>Details</summary>

## Key Features
- Syntax checks with libpg_query
- Optional schema-aware checks against a local database

## Limitations
- PostgreSQL only

## Notes
License: MIT or Apache-2.0. Selective: PostgreSQL projects.
</details>
