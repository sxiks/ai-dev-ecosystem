# Architecture Review Report

Report ID: RPT-005

Review Type: Architecture Review

Status: Accepted (Iteration 1)

Date: 2026-12-03

Reviewer: Repository Maintainer

Related Research Report:

- RPT-005-engineering-utilities.md

Related ADRs:

- ADR-001 — Adopt Superpowers as the Primary Engineering Methodology
- ADR-002 — Adopt ECC as a Curated Component Library
- ADR-007 — Platform Setup Automation in This Repository
- ADR-014 — Setup Phase and Automation Flows in the Roadmap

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

# Review Status

Iteration 1 accepted on 2026-12-03. Phase 5 remains open until Iteration 2 is reviewed.
