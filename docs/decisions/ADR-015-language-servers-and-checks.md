# ADR-015 — Language Servers and Command-Line Checks per Domain

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/lsps/`, command-line check utilities, the agent-based development flow, OpenCode 2 configuration
- Amends: ADR-012 (recommended configuration: formatters)

---

## Context

Only Claude Code (plugins) and Cursor (editor extensions) give agents language server diagnostics. OpenCode 2 runs no language servers (ADR-012), and Codex CLI and Gemini CLI have none built in; the community bridges examined are unmaintained or unlicensed. OpenCode 2 does have built-in formatters, off by default (RPT-005, Iteration 2).

---

## Decision

1. **Claude Code and Cursor use language servers**: LSP-001 Pyright and LSP-002 typescript-language-server through the official plugins (PLG-015, PLG-016); LSP-003 bash-language-server, LSP-004 yaml-language-server and LSP-005 the Dart analysis server through PLG-024 on Claude Code and through extensions on Cursor.
2. **Every platform runs the command-line checks of each domain**, and on OpenCode 2, Codex CLI and Gemini CLI they replace language servers:

| Domain | Checks |
|--------|--------|
| Backend, AI engineering | `ruff check`, `pyright` |
| Machine learning, data analysis | As above, plus `nbqa` for notebooks |
| Data engineering | `sqlfluff lint`; for PostgreSQL projects the Postgres Language Server CLI check (LSP-006; added on 2026-12-06, RPT-013; proposed) |
| Frontend, UI/UX design | `tsc --noEmit`, `eslint` |
| Mobile | `dart analyze` or `flutter analyze`; `tsc --noEmit` and `eslint` for React Native |
| DevOps and infrastructure | `shellcheck`, `hadolint`, `actionlint`, `yamllint` |
| Cybersecurity | `gitleaks`, Semgrep, SkillSpector before installing skills; dynamic checks below (added on 2026-12-06, RPT-010; accepted by the maintainer on 2026-12-06) |
| Dependencies (every domain; added on 2026-12-06, RPT-010; accepted by the maintainer on 2026-12-06) | `osv-scanner` (UTL-034), offline mode for private repositories; per language `pip-audit` (UTL-035) for Python and `npm audit` for JavaScript |
| Documentation (every domain) | `markdownlint-cli2`, `vale` (added on 2026-12-04, RPT-009) |

   Each project lists its checks in its instruction file (`AGENTS.md` or the platform equivalent), so the agent runs them before asking for review.
3. **OpenCode 2 formatters are turned on**: the recommended configuration of ADR-012 gains `"formatter": true`; built-in formatters run only when their executable and the project's configuration are present.
4. GPL-3.0 checkers (ShellCheck, Hadolint, yamllint) are used unchanged as separate programs.
5. **Dynamic checks for web projects** (added on 2026-12-06, RPT-010; accepted by the maintainer on 2026-12-06): ZAP (UTL-031) Baseline scan against the project's own app running locally before a release; ZAP Full scan and Nuclei (UTL-032) only by hand, only against apps the maintainer owns, never against third-party sites. Reports stay out of public issues. These checks run when the maintainer starts them; they are not part of every agent turn. Their practical coverage is validated in Phase 8 and they stay documented, not tested, until then.

---

## Consequences

### Positive

- The same diagnostics on all five platforms, without unmaintained bridges.

### Negative

- No code navigation (definitions, references) on OpenCode 2, Codex CLI and Gemini CLI.

---

## Related Decisions

- ADR-012 — OpenCode 2 as the OpenCode Target (amended by this ADR)
- ADR-014 — Setup Phase and Automation Flows in the Roadmap
