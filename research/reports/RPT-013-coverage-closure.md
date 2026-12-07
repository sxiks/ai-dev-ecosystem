# RPT-013 — Coverage Closure and Usage Model

**Phase 7, Iteration 7 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** maintainer request of 2026-12-06: close every *partial* item of RPT-011 §2.1 and §2.2 before Phase 7 closes (priority: knowledge management and persistent memory, cross-platform compatibility, token and cost control); decide the PLT-004 Gemini CLI re-check (delegated to the research); study the usage philosophy of Superpowers and ECC and their alternatives; define how the whole repository and ecosystem are used.
**Research date:** 2026-12-06
**Status:** accepted on 2026-12-06 (review: `docs/reviews/RPT-013-architecture-review.md`). Selection approved and resource files written; usage model validated with the requirement that its use be automated (§6.5). Nothing was installed, run or tested; compatibility stays documented, not tested.

---

## 1. Method

- Gaps resolved first with components from ecosystems already selected and licensed in the catalog (ECO-003 ECC, MIT, `4adeee6`; wshobson agents, MIT, `e66c24f`), then with new sources only where none fits (ADR-002, ADR-010).
- New sources: shallow clones with `scripts/intake_check.py` (ccusage `2228f95`, Compound Engineering `fc5b828`) or official documentation (MLflow, Postgres Language Server, Gemini CLI, Antigravity CLI).
- Philosophy: Superpowers `README.md` and `skills/using-superpowers/SKILL.md` at `22f0b46` (2026-11-03); ECC `README.md` and `manifests/install-profiles.json` at `4adeee6` (2026-11-19); Compound Engineering documentation.

## 2. How Each Partial Item Is Closed

Four kinds of closure, never mixed:

| Kind | Meaning |
|------|---------|
| **Component** | A component fills the gap (proposal, §3) |
| **Procedure** | A written procedure fills the gap (usage guide, memory protocol, test protocol) |
| **Scope** | The gap is outside the maintainer's learning path; recorded as *out of scope*, not as missing |
| **Phase 8** | The gap can only close by installing and testing, which Phase 7 does not do (ADR-014); the plan and the pass criteria are written now |

### 2.1 Domain-specific layers

| Domain | Partial in RPT-011 | Closure | Result after closure |
|--------|--------------------|---------|----------------------|
| Backend | Python only | **Component:** Node.js/Express (the stack of the maintainer's Bike Store project): AGT-034 Backend Architect, SKL-072 Backend Patterns, SKL-073 Database Migrations; TypeScript already covered by AGT-020, LSP-002. **Scope:** Go, Java, PHP and other backend languages out of scope (learning path: Python, JavaScript) | Covered (Python, Node.js) |
| Cybersecurity | 1 agent | **Component:** AGT-036 Security Auditor (DevSecOps, threat modeling, compliance) next to AGT-014 (code review); dynamic and dependency checks already decided (RPT-010) | Covered |
| AI engineering | No tracing; evaluation one skill | **Component:** UTL-036 MLflow (LLM tracing and evaluation, local); SKL-075 Eval Harness (eval-driven development) | Covered |
| Machine learning | 1 agent; no experiment tracking | **Component:** UTL-036 MLflow (experiment tracking, same tool as above); AGT-037 MLE Reviewer; AGT-038 MLOps Engineer (selective) | Covered |
| Data engineering | 1 agent, 2 skills, no SQL language server | **Component:** SKL-074 Postgres Patterns, SKL-073 Database Migrations, AGT-035 Database Reviewer (selective, PostgreSQL), LSP-006 Postgres Language Server (selective) | Covered |
| DevOps and infrastructure | 1 agent, 2 skills | **Component:** AGT-039 DevOps Troubleshooter. **Scope:** infrastructure as code (Terraform) and Kubernetes only when a project needs them; MCP-021 Kubernetes off by default | Covered at the needed scale |
| Mobile | 1 agent, 2 skills, 1 MCP | **Component:** SKL-064, SKL-066, SKL-067 (RPT-010, decided); AGT-040 Flutter Expert (selective) | Covered |
| UI/UX design | Redundant | Already handled: one component per task stage (RPT-999 §2) | Covered, overlaps marked |
| Frontend | Edge-data testing | SKL-065 break-ui (decided) | Covered |
| Data analysis | — | — | Covered |

### 2.2 Cross-cutting layers

| Layer | Partial in RPT-011 | Closure | Result after closure |
|-------|--------------------|---------|----------------------|
| **Knowledge management and persistent memory** | Engram uncatalogued; no protocol | MCP-028 Engram (decided); **Procedure:** memory protocol in the usage guide (§5 there): what goes to the repository and what to Engram, session start and end routine, topic keys, weekly review, secrets rule, Git Sync between the test machines, one instruction block for every platform's `AGENTS.md`; the *compound* step (§6.3) turns learnings into repository documents | Covered by design; **tested in Phase 8** |
| **Context recovery** | Missing | **Procedure:** workflow 8 (RPT-012) plus the session routines of the memory protocol | Covered by design; tested in Phase 8 |
| **Cross-platform compatibility** | Documented for 160, tested for none | **Phase 8:** test protocol written now (`docs/setup/compatibility-testing.md`): smoke test per layer, evidence format, order (base profile first), pass and fail rules, how values change in resource files. Testing needs installation, which Phase 7 does not allow | **Stays partial until tested.** Ready for Phase 8. Optional pilot in §7 |
| **Token and cost control** | No per-platform rules | **Component:** UTL-037 ccusage (local reports for Claude Code, Codex, OpenCode, Gemini CLI and more); **Procedure:** budget policy in the usage guide (§6 there): option A, task lanes, per-platform context commands, measurement baseline per workflow, monthly review, red flags | Covered by design; measured in Phase 8 |
| Automations | Waiting for Phase 8 | **Phase 8:** T-122 already planned (ADR-014, `docs/project/automation-flows.md`); entry criterion: a step is automated only after one manual run (ADR-007) | Planned |
| Platforms | Gemini CLI change | **Decision** (§4) | Covered |
| Models | Newer local models | Models update flow re-checks them (ADR-006); a GPU workstation measured first in Phase 8 | Planned |

## 3. Proposed Components

### 3.1 From ecosystems already in the catalog

| ID | Component | Source | Domain | Why | Overlap and limits | Proposal |
|----|-----------|--------|--------|-----|--------------------|----------|
| AGT-034 | Backend Architect | wshobson `plugins/data-engineering/agents/backend-architect.md` (309 lines, `model: inherit`) | Backend, Data engineering | API and service design for Node.js and Python | Generic architecture text; AGT-010 plans tasks, this designs services | Adopted |
| AGT-035 | Database Reviewer | ECC `agents/database-reviewer.md` (100 lines; Read, Grep, Glob, Bash) | Data engineering, Backend | PostgreSQL schema, query and migration review | Overlaps AGT-015 SQL Pro (writing SQL) | Selective: PostgreSQL projects |
| AGT-036 | Security Auditor | wshobson `plugins/security-scanning/agents/security-auditor.md` (156 lines, `model: opus`) | Cybersecurity | DevSecOps, threat modeling, compliance view | AGT-014 reviews code; this audits the system. `model: opus` replaced by the inherited model under option A | Adopted |
| AGT-037 | MLE Reviewer | ECC `agents/mle-reviewer.md` (162 lines) | Machine learning | Reviews data contracts, reproducibility, evaluation, rollback | — | Adopted |
| AGT-038 | MLOps Engineer | wshobson `plugins/machine-learning-ops/agents/mlops-engineer.md` (229 lines) | Machine learning | Pipelines, experiment tracking with MLflow | Cloud and Kubeflow parts are larger than a GPU workstation needs | Selective: projects that track experiments |
| AGT-039 | DevOps Troubleshooter | wshobson `plugins/distributed-debugging/agents/devops-troubleshooter.md` (155 lines) | DevOps | Logs, containers, CI failures | AGT-016 Debugger is for code | Adopted |
| AGT-040 | Flutter Expert | wshobson `plugins/multi-platform-apps/agents/flutter-expert.md` (195 lines) | Mobile | Flutter projects | AGT-028 covers mobile in general | Selective: Flutter projects |
| SKL-072 | Backend Patterns | ECC `skills/backend-patterns` | Backend | Node.js, Express and Next.js API patterns | SKL-012 API Design is language-neutral | Adopted |
| SKL-073 | Database Migrations | ECC `skills/database-migrations` | Backend, Data engineering | Safe, reversible migrations (PostgreSQL, Prisma, Drizzle and others) | — | Adopted |
| SKL-074 | Postgres Patterns | ECC `skills/postgres-patterns` | Data engineering, Backend | Schema, indexes, query tuning, security | — | Adopted |
| SKL-075 | Eval Harness | ECC `skills/eval-harness` | AI engineering | Evals defined before coding; pass@k tracking | SKL-024 LLM Evaluation (concepts) | Adopted |

Compatibility, documented, not tested, following the existing files of the same sources: skills Fully Compatible on the five targets; agents Native on Claude Code and Adaptable on the other four (tool allowlists are not carried over, as for AGT-027), adapted by the setup automation (ADR-007).

### 3.2 New sources

| ID | Component | Facts (2026-12-06) | Network and privacy | Proposal |
|----|-----------|--------------------|---------------------|----------|
| UTL-036 | MLflow | Apache-2.0, Linux Foundation project; experiment tracking, model registry; MLflow 3 adds LLM tracing with automatic instrumentation for 20+ libraries (OpenAI, Anthropic, LangChain and others) and evaluation; runs locally with a file or SQLite store | Anonymous usage data collected by default since 3.2.0; off with `MLFLOW_DISABLE_TELEMETRY=true` or `DO_NOT_TRACK=true`. Some new evaluation features were first released only in the managed Databricks version | Adopted: one tool for ML tracking and AI tracing, telemetry off |
| UTL-037 | ccusage | MIT · `2228f95` (2026-12-07) · reads local usage files of Claude Code, Codex, OpenCode, Gemini CLI, Antigravity and other agents; daily, weekly, monthly and session reports; offline pricing mode | One usage ping a day (version, OS, random ID; no log content); off with `ccusage telemetry disable` or `DO_NOT_TRACK=1`, and with `--offline` | Adopted: run with `--offline` and `DO_NOT_TRACK=1` |
| LSP-006 | Postgres Language Server | Supabase community; Rust; MIT or Apache-2.0 (npm `@postgres-language-server/cli`); uses PostgreSQL's own parser; editor plugins for VS Code, Cursor, Neovim | Optional connection to a local database for schema-aware checks | Selective: PostgreSQL projects; the CLI check runs on every platform |
| PLT-017 | Antigravity CLI | Google's replacement for Gemini CLI for individual accounts; closed-source binary (`agy`) | Google account OAuth or API key | Reference (§4) |
| MET-007 | Compound Engineering | MIT · `fc5b828` · EveryInc plugin: brainstorm → plan → work → review → **compound**; installers for Claude Code, Cursor, Codex and experimental converters for OpenCode, Gemini and others | 12 network lines (installer, research skills) | Reference: its *compound* step is adopted as a practice (§6.3), not the plugin (overlaps Superpowers) |

## 4. PLT-004 Gemini CLI (decision delegated to the research)

Facts:
- Google announced the transition on 2026-05-19; from 2026-06-18 Gemini CLI stopped serving the free Google sign-in, AI Pro and Ultra individual accounts; Google says Gemini CLI stays accessible with paid Gemini API keys and enterprise keys.
- The Gemini CLI documentation still lists a free tier for an **unpaid** API key (250 requests a day, 10 a minute, Flash only). The two official sources do not agree on whether unpaid keys keep working: **unverified until tested**.
- The code stays Apache-2.0 and maintained. Antigravity CLI is a closed-source replacement.

Decision proposed by the research:
1. **PLT-004 stays a target platform** (open source, skills, subagents, MCP, `GEMINI.md`; Superpowers and most components already support it).
2. Its access mode is recorded as **API key** (paid, or unpaid if the Phase 8 test confirms it); the Google sign-in path is removed from the guidance.
3. Gemini CLI moves to the **last place** in the Phase 8 setup order (after OpenCode, Claude Code, Codex and Cursor), so the uncertain free path does not block the rest.
4. **PLT-017 Antigravity CLI** is recorded as a reference alternative: closed source, so it does not meet the open-tool preference of the targets; re-evaluated if Gemini CLI loses API-key support.

## 5. Usage Philosophy: Superpowers, ECC and Alternatives

### 5.1 What each one believes

| Framework | Core idea | How it works day to day | Strength | Cost |
|-----------|-----------|-------------------------|----------|------|
| **Superpowers** (ECO-002, primary, ADR-001) | A *methodology*: discipline over improvisation; "Test-Driven Development", "Systematic over ad-hoc", "Complexity reduction", "Evidence over claims" | Skills trigger automatically: brainstorming → worktree → writing-plans → subagent-driven development or executing-plans → TDD → code review → finishing the branch. The agent must check for a relevant skill before any action ("if there is even a 1% chance a skill might apply… you must invoke it") | Consistent quality, built-in TDD and review, works on 17+ harnesses | Heavy for small tasks; process tokens on every request; rigid until learned |
| **ECC** (ECO-003, curated library, ADR-002) | A *toolbox / harness operating system*: "start with the workflow you need, not the full catalog" | Install profiles (`minimal`, `core`, `developer`, `security`, `research`, `full`); entry points by task (`/ecc:plan`, `tdd-workflow`, `/code-review`, `/build-fix`, `/save-session`, `/resume-session`, `/context-budget`); rules always on; hooks for deterministic checks; memory vault for handoffs between harnesses | Large, practical catalog; session save/resume; token settings | 328 skills, 72 agents: easy to overload context; Claude Code first |
| **Compound Engineering** (MET-007, reference) | Every unit of work should make the next one easier | Plan → work → review → **compound** (write the lesson where the next run reads it); planning and review take most of the time | Learning loop; simple to remember | Overlaps Superpowers; converters for other platforms are experimental |
| GSD Core (MET-006, reference) | Context isolation: fresh agents per wave of work | Phases and waves with clean contexts | Good on long projects | Extra process |
| Spec Kit, OpenSpec (MET-005, MET-004) | The specification is the artifact | `specify → plan → tasks → implement` (Spec Kit); delta specs for existing code (OpenSpec) | Traceable specs | Ceremony for small changes |
| BMAD Method (not recorded) | Simulated agile team (analyst, PM, architect, developer) | Phase-gated roles | Complete for large products | Too heavy for a single developer |

### 5.2 What to take from each

| From | Take | Leave |
|------|------|-------|
| Superpowers | The loop and its discipline: understand before building, plan, test first, review, verify with evidence | Running the full loop on trivial tasks |
| ECC | "Workflow first, not catalog"; small install profiles; session save and resume; hooks only for deterministic checks; token settings | Installing the full library |
| Compound Engineering | The *compound* step: after each task, record the lesson (repository document or Engram) | The plugin itself |
| OpenSpec | Delta specs for changes to existing code (already selective) | — |

### 5.3 Usage model proposed for this repository

One loop, three lanes, three levels — the same on every platform.

**The loop (five verbs):** Understand → Plan → Build (tests first) → Verify → Record.

| Verb | Superpowers / catalog component | Output |
|------|---------------------------------|--------|
| Understand | brainstorming; SKL-068 Understand Anything for existing code; Engram recall | Agreed goal |
| Plan | writing-plans (WKF-001); OpenSpec for changes to existing specs | Plan approved by the maintainer |
| Build | test-driven-development; executing-plans or subagent-driven-development; domain skills of the profile | Code with tests |
| Verify | verification-before-completion; domain checks (ADR-015); review agents; requesting-code-review | Evidence (checks, tests, review) |
| Record | Compound step: decision → repository; session summary → Engram | Next session starts smarter |

**Lanes (choose by task size):**

| Lane | When | What runs |
|------|------|-----------|
| S — small | Typo, small bug, one file, under about an hour | Understand in chat → failing test → fix → checks → one-line Engram note |
| M — feature | A feature or fix across files | Full loop with executing-plans in one session |
| L — project | New project or large change | Full loop with written spec, subagent-driven development, branch finish |

Superpowers already scales this way ("small changes get agreed in chat; projects get a written design"); the lanes make the choice explicit and save tokens.

**Levels (for learning, not permanent):**

| Level | Scope | Goal |
|-------|-------|------|
| 1 | One platform (OpenCode 2 or Claude Code), `base` profile + one domain, lanes S and M | Make the loop a habit |
| 2 | Domain profiles, review agents, security and dependency checks, Engram routines | Quality without reminders |
| 3 | Second platform, lane L with subagents, option B or C models, automation (Phase 8) | Scale |

## 6. Procedures Written for the Closure

The procedures live in the usage guide (`docs/project/usage-guide.md`) and the compatibility test protocol (`docs/setup/compatibility-testing.md`):

1. **Memory protocol** — repository vs Engram, session routines, topic keys, review, secrets, sync.
2. **Token and cost policy** — option A, lanes, context commands, ccusage measurement, monthly review.
3. **Compound step** — after each task: lesson to `docs/` (project truth) or Engram (working memory).
4. **Compatibility test protocol** — T-104 plan for Phase 8.

### 6.5 Usage automation (maintainer requirement of 2026-12-06)

The maintainer validated the usage model and asked that its use be automated. Design (built in Phase 8 as T-128, after one manual run of each step, ADR-007):

- **Inside the session, already automatic once installed:** Superpowers skills trigger the loop; the Engram plugin (OpenCode 2, Claude Code) recalls and saves memory and recovers after compaction; an `AGENTS.md` template carries the loop, the lane rule and the memory block for every platform.
- **Around the session, one launcher in this repository (`ai-dev`):** `new` (project template, pointer files, ignores, git hooks), `start` (renders the project's profile for the chosen platform, recalls memory, syncs Engram, launches the platform), `check` (the profile's checks), `usage` (ccusage offline report).
- **Repository level:** git hooks run Gitleaks, OSV-Scanner and the profile's checks before each commit.
- **Machine level:** a weekly user timer (installed by the system setup (outside this project)) writes the usage report and reminds the memory review.
- **Manual by design:** approvals, active security scans, model options B and C, anything paid.

Detail: usage guide §0 and §13.

## 7. What Cannot Close in Phase 7 (Frank Assessment)

- **Compatibility testing.** A value moves from *documented* to *tested* only after running the component on a test machine. Phase 7 forbids installation, and ADR-014 places testing in Phase 8. After this closure the layer is *ready to test*, not *tested*.
- **Pilot (declined on 2026-12-06):** a smoke test of the `base` profile on a GPU workstation before closing Phase 7 was offered; the maintainer chose to close this layer as *partial, ready to test* and start the tests with Phase 8 (round 1 of the protocol).
- Memory and token rules are designed, not measured; their first measurement is in Phase 8.

## 8. Effect on Counts (if approved)

Adds 7 agents, 4 skills, 2 utilities, 1 language server as adopted or selective (14), and 2 references (PLT-017, MET-007). With RPT-010 (13 adopted or selective, UTL-034 and UTL-035 confirmed on 2026-12-06), the adopted and selective set grows from 160 to 187.

## 9. Sources Consulted

Superpowers `README.md`, `skills/using-superpowers/SKILL.md` (`22f0b46`); ECC `README.md`, `manifests/install-profiles.json`, agent and skill files (`4adeee6`); wshobson agent files (`e66c24f`); ccusage repository (`2228f95`); Compound Engineering repository (`fc5b828`) and `every.to/compound-engineering`; `mlflow.org/docs` (tracing, usage tracking, environment variables); Postgres Language Server repository and npm package; Google Developers Blog (2026-05-19), `geminicli.com/docs/resources/quota-and-pricing`, The Register and The New Stack coverage of the Gemini CLI transition; framework comparisons (bswen 2026-08, DataCamp). Read on 2026-12-06.
