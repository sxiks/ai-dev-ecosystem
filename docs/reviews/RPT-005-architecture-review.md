# Architecture Review Report

Report ID: RPT-005

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-03

Reviewer: Repository Maintainer

Related Research Report:

- RPT-005-engineering-utilities.md

Related ADRs:

- ADR-001 — Adopt Superpowers as the Primary Engineering Methodology
- ADR-002 — Adopt ECC as a Curated Component Library
- ADR-007 — Platform Setup Automation in This Repository
- ADR-014 — Setup Phase and Automation Flows in the Roadmap
- ADR-015 — Language Servers and Command-Line Checks per Domain

---

# Objective

Review Phase 5 and decide which methodologies, utilities, language servers and workflows the project adopts. This review covers Iteration 1 (methodologies and utilities); Iteration 2 will be added as an addendum.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Setup and automation flows | Phase 8 Setup and Migration added; T-122 moves into Phase 5 (ADR-014, 2026-12-03) |
| Migration to OpenCode 2 | Postponed to Phase 8 (2026-12-03) |
| Phase 5 scope and delivery | Five parts in two iterations (2026-12-03) |
| Iteration 1 selection | Approved as proposed on 2026-12-03 |
| Iteration 2 proposal | Approved as proposed on 2026-12-03 |

---

# Iteration 1 — Methodologies and Utilities

Superpowers remains the primary methodology (ADR-001).

| Resource | Decision | Conditions and reasons |
|----------|----------|------------------------|
| MET-001 Spec-Driven Development | Adopted (pattern) | Source recorded: Superpowers brainstorming and writing-plans; living specifications through MET-004 |
| MET-002 Provider-Agnostic Engineering | Adopted (pattern) | Source recorded: Superpowers porting guide; applied through ADR-005 |
| MET-003 Bootstrap Philosophy | Superseded by ADR-007 | Not found in Superpowers |
| MET-004 OpenSpec | Selective | Only for projects that need living specifications; telemetry off (`OPENSPEC_TELEMETRY=0`) |
| MET-005 Spec Kit | Reference | Duplicates Superpowers' process; its OpenCode events plugin uses the OpenCode 1 configuration key |
| MET-006 GSD Core | Reference | Duplicates Superpowers' process; commits tasks and planning files by default |
| UTL-001 MarkItDown | Adopted | Without the Azure and YouTube extras; third-party plugins off |
| UTL-002 Scrapling | Selective | Public pages and the user's own sites; no anti-bot bypass and no paid proxies |
| UTL-003 Markdown Tools | Superseded by MET-005 | The file described Spec Kit under another name |
| UTL-004 AI Engineering Hub | Reference | Learning material |
| UTL-005 Rules Engine (ECC rules) | Selective | Common rules plus the languages of the project's domains (ADR-002) |
| UTL-008 Claude Code Security Review | Reference | Needs an API key as a repository secret; not hardened against prompt injection; local review covered by Claude Code's `/security-review`, PLG-017 and SKL-018 |

Domain coverage (utilities and methodologies layer) after Iteration 1: cross-cutting Superpowers, OpenSpec (selective) and ECC rules (selective); MarkItDown for AI engineering, data analysis and data engineering; Scrapling (selective) for data engineering and data analysis. Language servers and the remaining domains: Iteration 2.

---

# Iteration 2 — Language Servers, Workflows and Domain Coverage

| Resource or decision | Decision | Conditions and reasons |
|----------------------|----------|------------------------|
| ADR-015 | Accepted | Language servers on Claude Code and Cursor; command-line checks per domain on every platform; OpenCode 2 formatters on (amends ADR-012) |
| LSP-001 Pyright, LSP-002 typescript-language-server, LSP-003 bash-language-server, LSP-004 yaml-language-server, LSP-005 Dart analysis server | Adopted | Language servers where the platform runs them; their command-line forms elsewhere |
| UTL-009 Ruff, UTL-010 ESLint, UTL-011 SQLFluff, UTL-012 ShellCheck, UTL-013 Hadolint, UTL-014 actionlint, UTL-015 yamllint, UTL-016 Gitleaks, UTL-017 nbQA | Adopted | GPL-3.0 tools used unchanged as separate programs |
| PLG-024 Claude Code LSPs (boostvolt) | Selective | Only the bash, YAML, Dart and Terraform plugins, which have no official plugin |
| WKF-001 Spec-Driven Workflow | Adopted | Source recorded: Superpowers workflow skills |
| WKF-002 Research to Adoption | Superseded | Canonical in `docs/project/how-it-works.md` |
| Automation flows (T-122) | Designed | `docs/project/automation-flows.md`: source intake and phase research scripts at the close of Phase 5; agent-based development in Phase 8; models update after T-121 |
| MCP language server bridges | Not adopted | Unmaintained or without a license (RPT-005, section I2.2) |

Domain coverage (utilities and methodologies layer): every domain has its checks (ADR-015); cross-cutting Superpowers, OpenSpec (selective) and ECC rules (selective).

---

# Phase 5 Closure (2026-12-03)

Plan approved by the maintainer on 2026-12-03: no candidates left in the catalog, no "Not Verified" value on adopted or selective resources, the flow scripts delivered, and version 0.6.0.

## Candidates resolved (closes T-114)

| Resources | Decision | Replaced by or reason |
|-----------|----------|-----------------------|
| PLT-001 to PLT-005 | Adopted | Target platforms (ADR-005, ADR-012) |
| AGT-001 Planner, AGT-008 Task Splitter | Superseded | AGT-010 Planner and Superpowers writing-plans |
| AGT-002 Builder | Superseded | Superpowers subagent-driven development (WKF-001) |
| AGT-003 Review | Superseded | AGT-011 Code Reviewer |
| AGT-004 Ship | Superseded | Superpowers finishing-a-development-branch; AGT-027 for deployment |
| AGT-009 Validation | Superseded | Superpowers verification-before-completion and AGT-011 |
| AGT-005 Dev Code, AGT-006 Doc Master, AGT-007 QA Architect | Reference | The maintainer's own OpenCode agents; kept, rewritten or retired in Phase 8 (T-127) |
| ECO-004 GStack Workflow Chain, MCP-008, MCP-009, MCP-010 | Reference | GStack is reference only (ADR-003) |
| MCP-001 Browser Automation, MCP-011 GStack Playwright Wrapper | Superseded | MCP-005 Playwright MCP (and MCP-014 Chrome DevTools MCP) |
| MCP-002 Memory State | Reference | The workstation's Engram memory is reviewed in Phase 8 |
| MCP-003 Tool Orchestration, SKL-005 Context Compression | Reference | No concrete source |
| SKL-002, SKL-003, SKL-004 | Superseded | Superpowers brainstorming, writing-plans, test-driven-development and requesting-code-review |

Every file keeps its earlier content; the decision and its reason are recorded in a "Review 2026-12-03" note.

## Compatibility completed

The 29 adopted or selective resources with a "Not Verified" value now have documented values, from the platforms' own component organization (PLT-001 to PLT-005) and the sources' packaging:

- Agents: Gemini CLI reads Markdown subagents from `.gemini/agents/`, Cursor reads `.claude/agents/`, Codex CLI uses TOML agents in `.codex/agents/`, and OpenCode 2 agents are converted to `.opencode/agents/` (Adaptable, tool allowlists not carried over).
- Superpowers: plugins for Claude Code, Codex CLI and Cursor, and a Gemini CLI extension. ECC: `.opencode/`, `.codex/`, `.gemini/` and `.cursor/` packages.
- Official Claude Code plugins: Platform-Specific, with the equivalent on each other platform (checks of ADR-015, SKL-018 and Semgrep, the platform's own hooks, MOD-010) or "no equivalent".

`scripts/validate_status.py` now fails when an adopted or selective resource is "Not Verified" on a platform.

## Flow scripts

`scripts/intake_check.py` (source intake), `scripts/new_resource.py` and `scripts/check_links.py` (phase research) implement the automated steps of `docs/project/automation-flows.md`.

---

# Review Status

Iterations 1 and 2 and the Phase 5 closure accepted on 2026-12-03. Phase 5 is closed (version 0.6.0).
