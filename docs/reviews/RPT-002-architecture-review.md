# Architecture Review Report

Report ID: RPT-002

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-02

Reviewer: Repository Maintainer

Related Research Report:

- RPT-002-agents.md (Iterations 1 and 2)

Related ADRs:

- ADR-001 — Primary Engineering Methodology
- ADR-002 — Selective ECC Adoption
- ADR-005 — Multi-Platform Component Model
- ADR-008 — Agent Layer Composition
- ADR-009 — Development Domain Coverage (Iteration 3 addendum)

---

# Objective

Review both iterations of the Phase 2 research and decide which agents the project adopts, which sources stay as references and which are discarded.

The Knowledge Extraction Score (KES) is calculated with the method in `docs/architecture/evaluation-criteria.md`, as required from this review onward.

---

# Executive Summary

Twelve agent sources were researched: seven in Iteration 1 and five more in Iteration 2. Trifecta Perfecta was reclassified as a guide.

Superpowers, already adopted (ADR-001), contains the subagent prompts for the core roles inside its workflow: implementer, task reviewer, code reviewer, systematic debugging and verification. The maintainer decided to add a library of standalone agents on top of it, chosen agent by agent from every open-source source, preferring sources with multi-platform adapters.

After comparing the full text of 51 candidate agents, seven are selected: five from ECC and two from wshobson/agents. OpenAgentsControl was evaluated and stays as a reference, because its agents only work inside its own system. Multica is discarded for its license.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Scope of the agent layer | Superpowers plus a library of standalone agents (roles and domain specialists) |
| How agents are chosen | Agent by agent, comparing the full text across sources; sources with multi-platform adapters preferred |
| Multica | Discarded: the Multica License is not an OSI-approved license |
| Ruflo | Reference only; not installed |
| OpenAgentsControl | Evaluated in this review |
| Selection below | Approved on 2026-12-02 |

The maintainer chose a role library without naming its source; the same agent-by-agent comparison was applied to roles and to specialists.

---

# Source Evaluation

KES per source. Criterion scores (0 to 10) and weights from `docs/architecture/evaluation-criteria.md`; reasons in RPT-002, Iteration 2, section I2.7. Community uses commit and author counts because star counts were not available.

| Source | Practical Value (25%) | Compatibility (20%) | Community (15%) | Documentation (15%) | Maintainability (10%) | Learning Value (10%) | Future Potential (5%) | KES | Decision |
|---|---|---|---|---|---|---|---|---|---|
| wshobson/agents | 8 | 9 | 8 | 8 | 8 | 7 | 8 | 8.1 | Selective (2 agents) |
| agency-agents | 6 | 8 | 9 | 8 | 8 | 6 | 7 | 7.4 | Reference |
| OpenAgentsControl | 7 | 6 | 5 | 7 | 5 | 8 | 6 | 6.4 | Reference |
| VoltAgent/awesome-claude-code-subagents | 6 | 5 | 7 | 6 | 6 | 6 | 6 | 6.0 | Reference |
| davepoon/claude-code-subagents-collection | 5 | 5 | 8 | 6 | 5 | 6 | 6 | 5.8 | Reference |
| the-architect | 6 | 4 | 3 | 7 | 6 | 7 | 5 | 5.4 | Candidate (Phase 3) |
| ruflo | 4 | 5 | 7 | 6 | 4 | 5 | 5 | 5.1 | Reference |
| cyber-neo | 6 | 4 | 3 | 6 | 3 | 7 | 4 | 4.9 | Candidate (Phase 5) |
| all-deploy | 5 | 5 | 3 | 6 | 5 | 6 | 4 | 4.9 | Candidate (Phase 3) |
| 0xfurai/claude-code-subagents | 3 | 4 | 3 | 4 | 4 | 6 | 3 | 3.8 | Reference |
| Multica | — | — | — | — | — | — | — | — | Rejected (license) |

ECC is not scored here: it was reviewed in RPT-001 and is adopted selectively under ADR-002, which requires each component to be evaluated on its own. Its agents compete below on equal terms.

The score thresholds for each recommendation level are still not defined (`docs/architecture/evaluation-criteria.md`), so the decisions above come from the comparison, not from a threshold.

---

# Agent Comparison

Candidates for each role, read in full at the commits listed in RPT-002, Iteration 2, section I2.2.

| Role | Candidates compared | Selected | Main reason |
|---|---|---|---|
| Planner | ECC `planner`; agency-agents `specialized-master-plan-architect`; davepoon `planner`; OAC `architecture-analyzer`, `story-mapper` | ECC `planner` | Read-only tools; plan with steps, file paths, dependencies and risks; no dependency on other agents |
| Code review | Superpowers `code-reviewer`; ECC `code-reviewer`; OAC `reviewer`; agency-agents `engineering-code-reviewer`; wshobson `code-reviewer`; VoltAgent `code-reviewer`; davepoon `code-reviewer` | ECC `code-reviewer` | Pre-report gate (exact line, concrete failure, context read, defensible severity) and confidence filtering; Superpowers' reviewer stays inside its workflow |
| Testing | ECC `tdd-guide`; OAC `test-engineer`; agency-agents `testing-test-automation-engineer`; wshobson `test-automator`; VoltAgent `test-automator` | ECC `tdd-guide` | Red-green-refactor with a test run at each step; its commands are written for npm and need adapting to pytest |
| Python | ECC `python-reviewer`; wshobson `python-pro`; VoltAgent `python-pro`; davepoon `python-expert`; 0xfurai `python-expert` | ECC `python-reviewer` | Concrete procedure (diff, ruff, mypy) and Python-specific risks; the others are capability catalogs |
| SQL | wshobson `sql-pro`; VoltAgent `sql-pro`; 0xfurai `sql-expert`; ECC `database-reviewer`; agency-agents `engineering-database-optimizer` | wshobson `sql-pro` | Works across database engines; ECC's reviewer is PostgreSQL-only and reads a database URL from the environment |
| Debugging | wshobson `debugger` (incident-response and debugging-toolkit); VoltAgent `debugger`; davepoon `debugger` | wshobson `debugger` (incident-response) | Hypotheses, code path tracing, git bisect and structured findings; source has adapters. davepoon's version is the alternative |
| Security | ECC `security-reviewer`; wshobson `security-auditor`; VoltAgent `security-auditor`; agency-agents `security-appsec-engineer`, `security-ai-generated-code-auditor` | ECC `security-reviewer` | OWASP Top 10, secrets and input validation as a procedure; its commands are written for npm and need adapting to pip-audit. Final comparison with cyber-neo in Phase 5 |
| Implementation | Superpowers implementer prompt; OAC `coder-agent`, `opencoder`; agency-agents `engineering-senior-developer` | None | Covered by Superpowers' implementer prompt; OAC's agents depend on its system |
| Task management and orchestration | OAC `task-manager`; agency-agents `agents-orchestrator` | None | Covered by Superpowers subagent-driven development |
| Documentation | ECC `doc-updater`; OAC `documentation`; agency-agents `engineering-technical-writer`; wshobson `docs-architect`; VoltAgent `technical-writer` | None (postponed) | No portable candidate: ECC's is tied to TypeScript tooling, OAC's to its system, VoltAgent's to its `context-manager` |
| Data engineering | wshobson `data-engineer`; agency-agents `engineering-data-engineer`; VoltAgent `data-engineer` | None (postponed) | Not needed until the learning path reaches data engineering; wshobson's is the leading candidate |
| ADR management | OAC `adr-manager` | None | Tied to OAC's system and to a lighter ADR format than this repository uses |

## OpenAgentsControl

Every OAC agent sampled must call its ContextScout agent first, and its coding agents also require ExternalScout and its JSON task pipeline. The agents cannot be used one by one; OAC can only be adopted as a whole system, and the current version targets OpenCode 1 with a rewrite announced. It stays as a reference and can be reconsidered as a system after the OpenCode V1 or V2 decision (T-123) and its next release.

---

# Selected Agents

| Agent | Source | Role | Adaptation needed |
|---|---|---|---|
| `planner` | ECC (`agents/planner.md`) | Planning | — |
| `code-reviewer` | ECC (`agents/code-reviewer.md`) | Code review | — |
| `tdd-guide` | ECC (`agents/tdd-guide.md`) | Test-driven development | Test commands from npm to pytest |
| `python-reviewer` | ECC (`agents/python-reviewer.md`) | Python review | — |
| `sql-pro` | wshobson/agents (`plugins/database-design/agents/sql-pro.md`) | SQL | — |
| `debugger` | wshobson/agents (`plugins/incident-response/agents/debugger.md`) | Debugging | — |
| `security-reviewer` | ECC (`agents/security-reviewer.md`) | Security review | Audit commands from npm to pip-audit |

All seven are in the Claude Code format. On the other platforms they need an adapter (ADR-005); wshobson's adapter design is the reference for those files (ADR-007, T-125). Every compatibility value stays `Not Verified` until tested (T-104).

Inside the Superpowers workflow, Superpowers' own subagents are used. The seven agents are for standalone tasks outside that workflow.

---

# Relation to Existing Resource Files

`AGT-001` to `AGT-009` are linked to concrete components in T-25:

| Resource | Concrete components |
|---|---|
| `AGT-001` Planner Agent | ECC `planner`; Superpowers `writing-plans` |
| `AGT-002` Builder Agent, `AGT-005` Dev Code | Superpowers implementer prompt |
| `AGT-003` Review Agent | ECC `code-reviewer`; Superpowers code reviewer |
| `AGT-004` Ship Agent | all-deploy (candidate, Phase 3) |
| `AGT-006` Doc Master | None selected (postponed) |
| `AGT-007` QA Architect | ECC `tdd-guide` |
| `AGT-008` Task Splitter Agent | Superpowers `writing-plans` and subagent-driven development |
| `AGT-009` Validation Agent | Superpowers `verification-before-completion` |

---

# Rejected and Reference Sources

| Source | Decision | Reason |
|---|---|---|
| Multica | Rejected | Multica License, not OSI-approved (RPT-002, Iteration 2, I2.1) |
| ruflo | Reference | Size and security history (CVE-2026-59726, fixed); not installed |
| OpenAgentsControl | Reference | Agents depend on its own system; targets OpenCode 1 |
| agency-agents | Reference | No agent won its comparison; its installer remains a reference for multi-platform installation |
| VoltAgent/awesome-claude-code-subagents | Reference | Templated agents, many depending on its `context-manager` |
| davepoon/claude-code-subagents-collection | Reference | Most marketplace entries are third-party; its debugger is the alternative to wshobson's |
| 0xfurai/claude-code-subagents | Reference | Technology experts, no role agents; model pinned to one Claude version |

---

# Repository Impact

## Architecture

- `docs/decisions/ADR-008-agent-layer-composition.md`

## Knowledge Base

- `sources/agents/`: resource files for the seven agents and links from `AGT-001` to `AGT-009` (T-25)
- `research/research-sources.md`: Multica marked as rejected

## Research

- `research/reports/RPT-002-agents.md` (both iterations)

---

# Next Actions

1. Create the resource files of the seven agents and link `AGT-001` to `AGT-009` (T-25).
2. Regenerate the indexes, validate and close Phase 2 (T-26); release version 0.3.0.
3. Compare cyber-neo with `security-reviewer` and `claude-code-security-review` in Phase 5.
4. Reconsider OpenAgentsControl as a system after the OpenCode V1 or V2 decision.

---

# Final Conclusion

The agent layer has two levels: Superpowers' subagents inside its workflow, and seven standalone agents for review, planning, testing, Python, SQL, debugging and security. Each was chosen on its own text, not on the size of its source, and none has been tested on a platform yet.

---

# Iteration 3 Addendum (2026-12-02)

After this review was accepted, the maintainer defined ten development domains (ADR-009) and asked that their agents be researched before Phase 2 closes. RPT-002, Iteration 3 compared 63 candidates for eight domains; the maintainer approved the following twelve agents on 2026-12-02, in addition to the seven above:

| Domain | Agent | Source |
|---|---|---|
| UI/UX design | `ui-ux-designer` | wshobson/agents |
| UI/UX design | `accessibility-expert` | wshobson/agents |
| Frontend | `frontend-developer` | wshobson/agents |
| Frontend | `typescript-reviewer` | ECC |
| AI engineering | `ai-engineer` | wshobson/agents |
| AI engineering | `rag-pipeline-reviewer` | ECC |
| Machine learning | `ml-engineer` | wshobson/agents |
| Data analysis | `data-scientist` | wshobson/agents |
| Data analysis | `data-visualization-engineer` | agency-agents |
| Data engineering | `data-engineer` | wshobson/agents |
| DevOps and infrastructure | `deployment-engineer` | wshobson/agents |
| Mobile | `mobile-developer` | wshobson/agents |

Reasons per domain: RPT-002, Iteration 3, section I3.3. The data engineering agent, postponed above, is now selected. The documentation agent remains postponed. Non-agent findings (ux-skill, Open Design, claude-octopus, security-harness) go to their phases.

---

# Review Status

Research Validated

Architecture Approved

Ready for Knowledge Base Update
