# RPT-012 — Operational Architecture

**Phase 7, Iteration 6 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** how the selected ecosystem is used day to day (maintainer request of 2026-12-06): per-domain work with each platform's native mechanisms, model responsibilities, persistent knowledge (Markdown, Engram, Obsidian), eight real workflows, the repository architecture and the input for the Phase 8 usage manual.
**Research date:** 2026-12-06
**Status:** accepted on 2026-12-06 (review: `docs/reviews/RPT-012-architecture-review.md`), revision 2, with the maintainer's decisions 4 to 6. Nothing here is installed, configured or tested.
**Amended on 2026-12-07:** section 3 by ADR-020 (option C for paid providers, B or C for free and open-source models, A as fallback; Gemini CLI now documents a `model` per subagent, so "Not supported natively" in §3.3 is outdated). Cursor is now Grok Build (ADR-021). Section 2 is also amended by ADR-023 (2026-12-07): a project declares several profiles; agents and MCP servers are activated per session. The text below is kept as accepted.

---

## 0. Maintainer Decisions of 2026-12-06 Recorded Here

| # | Decision | Section |
|---|----------|---------|
| 1 | Understand Anything (SKL-068) adopted as part of the `base` profile, on demand | §2.2 |
| 4 | **Option A (one model)** is the active, default configuration of the first Phase 8 setup. Options B and C stay documented and ready, with their assignments and per-platform settings; switching between A, B and C must not require redesigning the ecosystem. Fallback chains and the privacy rules of RPT-011 apply. No extra models, paid providers or orchestration systems are turned on in the initial configuration | §3 |
| 5 | Obsidian **postponed**: not installed and not part of any profile in Phase 8 until it shows real value. Memory: repository Markdown (adopted) and Engram (adopted) | §4 |
| 6 | `ai-workspace` is **not created** in Phase 8; this repository holds the operational configuration (agents, domain and platform profiles, skill selection and installation, workflows, templates, manuals). A separate AI experimentation repository is planned, not created. Repository names may be revised (reference proposals: `ai-engineering-hub`, `ai-model-lab`) | §6 |

**Correction to revision 1:** revision 1 placed templates and profiles in `ai-workspace`. That contradicted ADR-007 (2026-12-02), which already moved platform configuration and setup automation into this repository. Revision 2 removes every dependency on `ai-workspace`.

## 1. Principles

1. One shared instruction file per project (`AGENTS.md`); each platform's own file (`CLAUDE.md`, `GEMINI.md`, Cursor rules) points to it instead of copying it.
2. Load per domain, not everything: a domain profile turns on only its skills, agents, MCP servers and checks.
3. Truth lives in the repository (decisions, specs, status); working memory lives in Engram; neither replaces the other.
4. One model by default (option A); the model is a setting of the profile, so B or C can be turned on later without touching agents, skills or workflows.
5. Every model choice has a fallback, and the fallback respects the privacy rule of ADR-006.
6. Native mechanisms first; a script only where no platform offers one.

The day-to-day usage model (one loop, three lanes, three learning levels) built from the Superpowers, ECC and Compound Engineering philosophies is in RPT-013 §5 and the usage guide.

## 2. Domain Profiles

### 2.1 Are "profiles" native?

| Platform | Native mechanism (documented) | Is it a "profile"? |
|----------|-------------------------------|--------------------|
| OpenCode 2 | Agents: "a system prompt, model preference, permissions and display details in a named assistant profile"; Markdown files in `.opencode/agents/` or `~/.config/opencode/agents/`; `default_agent`; Tab switches primary agents | **Yes, native** |
| Codex CLI | Profile files `~/.codex/<name>.config.toml`, selected with `--profile` (experimental; not in the IDE extension) | **Yes, native** (model, reasoning, approvals; not skills) |
| Claude Code | Settings scopes (user, project, local), subagents, skills, plugins enabled per project, MCP servers per project and `/mcp` toggles | **No single profile object**; built from project settings |
| Gemini CLI | Settings scopes (system, user, project), extensions enabled or disabled, hierarchical `GEMINI.md` | **No**; built from project settings and extensions |
| Cursor | Project rules (four application types), user rules, MCP toggles | **No**; built from rules |

**Conclusion:** a *domain profile* is a project concept defined once and rendered per platform: an OpenCode agent, a Codex profile file, and project settings on Claude Code, Gemini CLI and Cursor. The definitions and their renderings live **in this repository**, next to the setup automation (ADR-007; layout decided in T-125).

### 2.2 Profile contents

| Profile | Agents | Skills on | MCP servers on | Checks |
|---------|--------|-----------|----------------|--------|
| `base` (always) | — | SKL-001 (or MOD-020), Superpowers, **SKL-068 Understand Anything on demand** | MCP-028 Engram; Context7 on request | Gitleaks before commit; OSV-Scanner; `ccusage --offline` for usage¹ |
| `backend` | AGT-010, AGT-011, AGT-012, AGT-013, AGT-015, AGT-016, AGT-034¹ | SKL-009 to SKL-012; Node.js: SKL-072¹, SKL-073¹ | MCP Toolbox for Databases when a database exists | Python: `ruff`, `pyright`, `pip-audit`; Node.js: `tsc`, `eslint`, `npm audit` |
| `frontend` | AGT-019, AGT-020 | SKL-016, SKL-017, SKL-054, SKL-065 | Playwright, Chrome DevTools, shadcn | `tsc`, `eslint`, `npm audit` |
| `ui` | AGT-017, AGT-018 | SKL-037, SKL-038, SKL-042, SKL-064, SKL-069 (web), SKL-047 as finish gate; motion skills on request | Playwright | `tsc`, `eslint` |
| `security` | AGT-014, AGT-036¹ | SKL-018, SKL-019, SKL-020, SKL-021 | Semgrep MCP only for repeated queries | Gitleaks, Semgrep, SkillSpector; ZAP Baseline (UTL-031); Nuclei (UTL-032) as complement; OSV-Scanner |
| `ai` | AGT-021, AGT-022 | mcp-builder, rag-implementation, llm-evaluation, SKL-075¹ | Context7 | `ruff`, `pyright`; MLflow tracing (UTL-036¹) |
| `ml` · `data` | AGT-023, AGT-037¹, AGT-038¹ (selective) · AGT-024, AGT-025 | ML and analysis skills, jupyter-notebook | Jupyter MCP, DuckDB MCP | `ruff`, `pyright`, `nbqa`; MLflow tracking (UTL-036¹) |
| `data-eng` | AGT-026, AGT-035¹ (PostgreSQL) | data-quality-frameworks, airflow-dag-patterns, SKL-073¹, SKL-074¹ | dbt MCP, DuckDB MCP | `sqlfluff`; Postgres Language Server (LSP-006¹, PostgreSQL) |
| `devops` | AGT-027, AGT-039¹ | docker-patterns, github-actions-templates | none by default (`docker`, `gh` CLI) | ShellCheck, Hadolint, actionlint, yamllint |
| `mobile` | AGT-028, AGT-040¹ (Flutter) | react-native-skills or dart-flutter-patterns, SKL-064, SKL-066, SKL-067 | Mobile MCP | `dart analyze` or `tsc` + `eslint` |
| `docs` | AGT-029, AGT-030 | SKL-056 to SKL-061 | — | `markdownlint-cli2`, `vale` |

¹ Added by RPT-013 (coverage closure), approved on 2026-12-06.

Combining profiles is allowed (for example `backend` + `security` for a review); the rule is to start from `base` plus one domain. Understand Anything in `base`: area-level skills (`understand-diff`, `understand-explain`) first; a full `/understand` only for a new or unfamiliar codebase; `.ua/` in `.gitignore`.

## 3. Model Responsibilities

### 3.1 Options

| Criterion | A. One model for everything | B. Specialized model per role | C. Hybrid: one main model, escalation and cheap helpers |
|-----------|----------------------------|-------------------------------|----------------------------------------------------------|
| Quality | Limited by that model | High where roles match model strengths | Main model quality, stronger model on hard decisions |
| Tokens | Highest on routine work if the model is large | Context duplicated across roles | Cheap helpers absorb searches; escalation only when needed |
| Latency | Lowest overhead | Handoffs add latency | Small overhead on escalation |
| Availability | One point of failure | Many providers to keep working | Main plus a fallback chain |
| Cost | Simple, predictable | Hard to predict | Predictable; escalation adds cost |
| Tools | Same everywhere | Tool-calling quality varies by model | Main model holds the tools |
| Context transfer | None | Every handoff loses context | Escalation sees the shared context (advisor) or a summary |
| Complexity | Lowest | Highest (Oh My OpenAgent is the example: 16,982 files) | Medium; native features cover it |
| Free-only viability | Works with one free model, within its caps | Poor: several free quotas, uneven tool calling | Good: free main model, local helpers |

### 3.2 Active configuration: option A (decided)

One model per platform session, the same for every agent, subagent and profile. No advisor, no subagent model override, no per-agent models, no orchestration plugin.

| Platform | Setting that keeps A | Notes |
|----------|----------------------|-------|
| Claude Code | Model chosen at start (`/model`); advisor off (`CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1` or not enabled); `CLAUDE_CODE_SUBAGENT_MODEL` unset | Subagents inherit the main model |
| OpenCode 2 | One `model` in the configuration; no `model:` in agent files | Agents inherit the default |
| Codex CLI | Default configuration only; no extra profile files | — |
| Gemini CLI | One model (Flash with an unpaid key, or the paid model) | — |
| Cursor | Account model | — |

### 3.3 Prepared, not active: options B and C

Kept so that switching is a configuration change, not a redesign. Only the model fields change; agents, skills, profiles and workflows stay the same.

| Platform | Option B (role → model) | Option C (main · escalation · helpers) |
|----------|-------------------------|----------------------------------------|
| Claude Code | Per-subagent `model:` in agent files (planning, review, search) | Sonnet · advisor tool (`/advisor opus`, experimental) or `opusplan` · `CLAUDE_CODE_SUBAGENT_MODEL=haiku` |
| OpenCode 2 | `model:` per agent file (`plan`, `build`, `review`) | Main per agent · a `plan` or `review` agent with a stronger model · Explore and Scout with a cheap or local model |
| Codex CLI | One profile file per role | Default profile · `--profile deep-review` · — |
| Gemini CLI | Not supported natively (one model per session) | Not supported natively |
| Cursor | Model picker per chat | Model picker per chat |

Switching rule: change the model fields of the profile renderings (this repository) and record the change in an ADR; turning on B or C, a paid provider or an orchestration system is never automatic.

### 3.4 Fallback chain (all options)

Paid main model, if any → free hosted model allowed for that repository → local model on a GPU workstation. For educational, partner, client and private repositories the chain skips every provider that may train on prompts (ADR-006, RPT-011 §5.2).

## 4. Persistent Knowledge

| Layer | Decision (2026-12-06) | Mechanism | What it stores | Maintenance risk |
|-------|----------------------|-----------|----------------|------------------|
| Markdown in the repositories | **Adopted** | Files versioned with the code; every agent reads them | Decisions (ADRs), documentation, specifications, status, project rules — the project's truth | Low; reviewed in commits |
| Engram (MCP-028) | **Adopted** | SQLite with full-text search behind an MCP server; project-aware; Git Sync between the test machines; local mode, cloud off | Session summaries, discoveries, "where I left off", context recovery | Medium: stale entries or a saved secret; review with its TUI |
| Obsidian | **Postponed** | Free desktop app over a folder of local Markdown files (a vault); proprietary code | Would hold personal notes, research and learning | Not installed or used in Phase 8 |

Kept documented for a future evaluation (nothing installed): Obsidian as a local Markdown notes app; SKL-070 Obsidian Skills (reference) with `obsidian-cli`, Bases and JSON Canvas; MCP integrations `mcp-obsidian` and `obsidian-mcp-server` (need the Local REST API community plugin); Engram's beta export to Obsidian; MCP-029 Basic Memory (reference) as a compatible alternative. Re-evaluation trigger: the maintainer finds a concrete need for personal notes that repository Markdown and Engram do not cover.

## 5. Eight Workflows

All rows use option A (one model); the fallback applies when a quota or tool is unavailable. "Template" means a project template kept in this repository (layout decided in T-125).

| # | Workflow | Platform | Profile · agents · skills | MCP | Steps | Context and memory | Invocation | Output | Fallback |
|---|----------|----------|---------------------------|-----|-------|--------------------|------------|--------|----------|
| 1 | New project | OpenCode 2 or Claude Code | `base` + domain; Superpowers brainstorming and writing-plans (WKF-001); SKL-052 `--quick` on the stack choice | Engram, Context7 | Brainstorm → spec → plan → approve → scaffold with TDD → checks → commit after approval | `AGENTS.md` from the template in this repository; decision saved to Engram | `opencode` then `/agent plan`; or `claude` in the new folder | Spec, plan, scaffold, first ADR | Free model allowed for the repository; local model |
| 2 | Feature in an existing project | Same | `base` + domain; `/understand-diff` or `/understand-explain` on the area if unfamiliar | Engram | Recall from Engram → plan → tests first → implement → review agent → checks | Engram search on the module; short session per feature | `engram search <module>`; then the agent | Branch with tests and change | Same platform with the fallback model |
| 3 | Data analysis | OpenCode or Claude Code; **local model** for private data | `data`; AGT-024, statistical-analysis, jupyter-notebook | Jupyter, DuckDB | Load → explore → test hypotheses in code → charts → findings | Data stays in files; notebook checked with `nbqa` | `@data-scientist` (OpenCode agent of AGT-024) | Notebook, figures, short report | Local model on a GPU workstation |
| 4 | AI solution | Claude Code or OpenCode | `ai`; AGT-021, rag-implementation, llm-evaluation, AGT-022 review | Context7, Engram | Spec → evaluation set first → build → evaluate → review | Evaluation results in the repository | Profile `ai` | Code, evaluation report | Free hosted model for public prototypes only |
| 5 | ML training and evaluation | OpenCode or Codex; training on a GPU workstation CPU or a free notebook service | `ml`; frame-ml-problem, build-ml-pipeline, evaluate-ml-pipeline | Jupyter | Frame → baseline → pipeline → evaluate → document | Experiment notes in the repository | Profile `ml` | Pipeline, metrics, model card | Local model for code |
| 6 | Code review and security audit | Claude Code or OpenCode | `base` + `security` + language reviewer | Semgrep MCP only for repeated queries | Threat model → Semgrep, Gitleaks, OSV-Scanner → ZAP Baseline on the local app → Nuclei if needed → reviewer agent → differential review → report | Findings to Engram and an issue (reports stay private) | `/security-review` or the reviewer agents | Findings with severity and fixes | Free model on public code only |
| 7 | Free-only work | OpenCode 2 with Zen free models or OpenRouter `:free`; Gemini CLI with an unpaid key; Ollama on a GPU workstation for private code | `base` + one domain, fewer skills | Engram only | Same steps, smaller tasks, one session per task | Engram carries state across quota resets | `opencode` with a free model | Same as the task | Next free provider, then local |
| 8 | Resuming after days | Any | `base` | Engram | Read `docs/status` and the last ADRs → `engram context <project>` → `git log` since the last session → `/understand-diff` if much changed → plan | Engram session summaries; repository status | `engram context`, then the agent | A short plan to continue | Repository files alone if Engram is unavailable |

## 6. Repository Architecture

### 6.1 Current and planned repositories (decision 6)

| Repository | State | Role |
|------------|-------|------|
| `ai-knowledge-base` (this one) | Active | Research, documentation and decisions; **operational configuration**: agent configuration and maintenance, domain and platform profiles, skill selection, organization and installation, workflow design, operational settings and templates, manuals, procedures and tracking; setup automation of the AI platforms (ADR-007) |
| System setup (outside this project) | — | Operating system, dotfiles, package installation and configuration of development tools (installs binaries such as Ollama, Engram, CLIs and language servers) |
| `ai-lab` (AI experimentation) | **Planned, not created** | Experiments and evaluations: paid and free models and their limits, local models, uncensored models, comparisons, provider, API and interface tests, benchmarks, configurations and conclusions. Results that change the ecosystem come back here as reports and ADRs |
| `ai-workspace` | **Not created in Phase 8** | No role; its former responsibilities are in this repository since ADR-007 |

### 6.2 What moves into this repository

| Item | Before (revision 1) | Now |
|------|---------------------|-----|
| Domain profiles and their per-platform renderings | `ai-workspace` | This repository (layout in T-125) |
| `AGENTS.md` project template | `ai-workspace` | This repository |
| Workflow definitions | `ai-workspace` | This repository (`docs/project/automation-flows.md` and the templates) |
| Skill installation references and manifests | `ai-workspace` | This repository (T-125) |
| Binary installation | System setup (outside this project) | Unchanged |

### 6.3 Repository names (decided on 2026-12-06: `ai-dev-ecosystem` and `ai-lab`)

Decided: this repository becomes **`ai-dev-ecosystem`**; the experimentation repository will be **`ai-lab`**; the system setup stays outside this project. The rename is done after Phase 7 closes (T-129). Candidates that were considered: Note: `ai-engineering-hub` is already the name of a popular public repository (`patchy631/ai-engineering-hub`, already in this catalog as UTL-004 AI Engineering Hub), which makes searches and links ambiguous.

| For this repository (knowledge, decisions, configuration) | For the experimentation repository |
|-----------------------------------------------------------|------------------------------------|
| `ai-engineering-hub` (name collision noted) | `ai-model-lab` |
| `ai-dev-ecosystem` | `ai-lab` |
| `agentic-dev-kit` | `model-playground` |
| `ai-dev-handbook` | `llm-bench-lab` |
| `ai-coding-system` | `ai-experiments` |
| `devai-hub` | `model-arena` |
| `ai-workbench` | `ai-eval-lab` |
| `ai-engineering-base` (closest to the current name) | `ai-sandbox` |

Impact of a rename of this repository, checked on 2026-12-06:

| Place | Effect |
|-------|--------|
| Files naming the repository: `scripts/build_catalog.py`, `docs/project/vision.md`, `docs/status/project-status.json`, the setup pages, this report | Text and paths to update in one commit |
| GitHub URL, local remotes and folder names | GitHub redirects renamed repositories; remotes and local folder names to update by hand |
| Engram project names | Engram keeps its first project label through remote renames; a fresh clone under the new name may create a second project (`engram projects merge` exists) |
| Project dashboard (artifact) and patch procedure | Titles and paths to update |
| ADR-005, ADR-007 and CHANGELOG mentions of `ai-workspace` | History: kept as written; a new ADR records the current map |

ADR-017 (repository map, accepted on 2026-12-06) records the decision 6 map; a rename, if approved, is a separate change after Phase 7.

## 7. Input for Phase 8

| Item | Where | Shared or adapted | Automated or manual |
|------|-------|-------------------|---------------------|
| Platforms | GPU workstation: all five; light laptop: OpenCode and Claude Code first | Shared `AGENTS.md`; platform files adapted | Manual first, then scripted (ADR-007) |
| Model | One model per platform (option A); Ollama on a GPU workstation after measuring the GPU | Same fallback rules | Manual key setup (secrets never in repositories) |
| Engram | the test machines, local mode, Git Sync between them | Shared memory | `engram setup <platform>`: scripted after one manual run |
| Profiles | Definitions and renderings in this repository | One definition, five renderings | Rendering scripted after one manual run |
| Skills | skills CLI (UTL-030, telemetry off) or each source's installer | Shared folders where the platform allows | Scripted after a SkillSpector scan |
| Checks | Per domain (ADR-015, with the proposed dynamic and dependency checks) | Shared | Scripted; ZAP and Nuclei run only by hand against the maintainer's own apps |
| Context recovery | Workflow 8 | Shared | Manual habit, documented in the usage guide |
| Obsidian | — | — | Not installed (postponed) |

## 8. Sources

RPT-010, RPT-011 and the official documentation listed there; `v2.opencode.ai/agents.md`; `developers.openai.com/codex/config-advanced`; `code.claude.com/docs/en/advisor`; Engram `README.md` and `DOCS.md` at `11521f4` (project detection and merge); Obsidian license page; ADR-005 and ADR-007. Read on 2026-12-06.
