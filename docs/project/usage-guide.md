# Usage Guide

**Status:** approved design (RPT-012 and RPT-013, accepted on 2026-12-06). It describes how the repository and the selected ecosystem are meant to be used; **nothing in it is installed or tested yet** (T-104). Each part becomes final after it is run on a test machine in Phase 8. Profiles, templates and workflow definitions live in this repository (ADR-007, ADR-017); binaries are installed by the system setup (outside this project).

---

## 0. In Practice (once Phase 8 automation exists)

Day to day the maintainer only does this; everything else is automatic (§13):

```bash
ai-dev new bike-api --profiles backend,frontend,security   # once per project: AGENTS.md, hooks, ignores
ai-dev start                              # each session: the project's profiles, memory recall, launches the platform
ai-dev start --profile frontend           # or focus one session on one profile
#   … talk to the agent: say what you want; the loop and the lane run by themselves …
git commit                                # checks run by themselves; you review and approve
ai-dev usage                              # when you want to see tokens and costs
```

Until the automation is built (T-128), the same steps are done by hand following §4.

## 1. Two Ways to Use This Repository

| You want to… | Use | Start at |
|--------------|-----|----------|
| **Work on a project with AI agents** | The ecosystem: loop, lanes, profiles, memory | §2 to §11 of this guide |
| **Decide which tools to use** | The knowledge base: catalog, reports, decisions | [`sources/CATALOG.md`](../../sources/CATALOG.md), [`decisions/`](../decisions/README.md) |
| **Add or evaluate a new tool** | The research workflow | [how-it-works.md](./how-it-works.md): intake → report → review → ADR |
| **Set up a machine** | Setup hub and automation (Phase 8) | [setup/README.md](../setup/README.md) |

Golden rule, taken from ECC: **start from the workflow you need, not from the catalog.** The catalog is a menu of 240 resources; a session uses a handful.

## 2. The Philosophy in One Page

Superpowers (ADR-001) gives the discipline, ECC (ADR-002) gives the toolbox, Compound Engineering gives the learning habit (RPT-013 §5). They become one loop:

```
Understand → Plan → Build (tests first) → Verify → Record
```

| Step | What happens | Main components |
|------|--------------|-----------------|
| Understand | Agree on the goal before code; read the existing code | Superpowers brainstorming; SKL-068 Understand Anything; Engram recall |
| Plan | Small steps with files and checks; you approve | Superpowers writing-plans (WKF-001); OpenSpec for changes to existing specs |
| Build | Failing test first, then the code | test-driven-development; executing-plans or subagent-driven-development; profile skills |
| Verify | Evidence, not claims | verification-before-completion; domain checks (ADR-015); review agents |
| Record | Write down what the next session needs | Decision → repository; session summary → Engram (§5) |

### Lanes: match the process to the task

| Lane | Typical task | Steps |
|------|--------------|-------|
| **S** | Typo, small bug, one file | Goal in one message → failing test → fix → checks → one-line Engram note |
| **M** | Feature or fix across files | Full loop, plan in chat, executing-plans in one session |
| **L** | New project, large change | Full loop with a written spec, subagent-driven development, branch finish |

If unsure, start in M. Superpowers asks to check for a relevant skill before acting; the lane tells you how much of the loop to run.

### Levels: how to learn the system

| Level | Use | Move on when |
|-------|-----|--------------|
| 1 | One platform (OpenCode 2 or Claude Code), `base` + one domain profile, lanes S and M | The loop is a habit |
| 2 | All domain profiles you need, review agents, security and dependency checks, memory routines | Reviews rarely surprise you |
| 3 | Second platform, lane L with subagents, model tiers of ADR-020, automation | Phase 8 tests are done |

## 3. Profiles

A profile = agents + skills + MCP servers + checks for one domain, defined once and rendered for each platform (RPT-012 §2). A project declares as many profiles as it needs, always with `base` (ADR-023): the skills of all of them are available, while agents, subagents and MCP servers are activated per session (`ai-dev start --profile <p>` focuses one session). Change the list with `ai-dev profile add <p>` or `ai-dev profile remove <p>`. Until `ai-dev` exists (T-128), the cross-cutting subagents (SAG-006 to SAG-017 and SAG-021 to SAG-026) and AGT-014 Security Reviewer are installed globally, and the domain agents stay rendered in a local library (`scripts/render_agents.py`), because every installed agent adds its description to every session (maintainer decision of 2026-12-08).

| Your task | Profile |
|-----------|---------|
| API, server, Python or Node.js | `backend` |
| React or web interface code | `frontend` |
| Design, layout, AI-looking UI | `ui` |
| Security review or audit | `security` |
| LLM app, RAG, agents | `ai` |
| Models, training, evaluation | `ml` |
| Notebooks, statistics, charts | `data` |
| SQL, pipelines, dbt | `data-eng` |
| Docker, CI, shell, deploys | `devops` |
| React Native, Flutter, mobile web | `mobile` |
| Writing documentation | `docs` |

How a profile appears on each platform: an agent file (OpenCode 2), a profile file (Codex CLI), project settings and enabled skills (Claude Code, Gemini CLI), rules (Grok Build).

## 4. A Session, Step by Step

**Start (2 minutes)**
1. Open the project folder on the chosen platform; it reads `AGENTS.md`.
2. Pick the lane and, if the session is about one area, the profile to focus on (ADR-023).
3. Recall: `engram context <project>` or ask the agent to use its memory tool.
4. Check the repository is allowed for the configured model (ADR-006 privacy rule).

**During**

| Need | Do |
|------|----|
| Unfamiliar code | `/understand-diff` or `/understand-explain` on that area; full `/understand` only for a new codebase |
| Library documentation | Context7 on request |
| Many files or long logs | A read-only subagent: SAG-006 Code Explorer, SAG-011 Error Detective, or the platform's own explorer (§6a) |
| Hard decision | Ask for options and decide yourself; with a paid provider, an escalation-tier subagent (SAG-017 Architecture Critic, SAG-018 Threat Modeling) gives a second opinion (ADR-020) |
| Context getting long | Save a summary to Engram, then compact or start a new session (§6) |

**End (3 minutes)**
1. Checks pass (ADR-015), Gitleaks, OSV-Scanner.
2. **Record:** decisions and rules → repository (ADR, spec, `docs/`); session summary → Engram.
3. Commit only after your review; never AI attribution in messages.

## 5. Memory Protocol

| Store | Holds | Never holds |
|-------|-------|-------------|
| **Repository Markdown** (adopted) | Decisions, specifications, rules, status, documentation — the truth | Personal notes, secrets |
| **Engram** (adopted, local mode) | Session summaries, discoveries, where you left off, gotchas | Secrets, keys, personal data of others, anything that must be authoritative |
| Obsidian | Postponed (RPT-012 §4) | — |

Routines:
- **Session start:** recall the project context; read the latest status and ADRs if more than a few days passed.
- **Session end:** one summary with three lines: what changed, what is pending, the next step.
- **Topic keys:** `project/area` (for example `bike-store/auth`) so searches find related notes.
- **Promotion:** if a memory note turns into a rule or decision, write it into the repository and mark the note as promoted.
- **Weekly review:** open Engram's TUI, delete stale or wrong notes, check nothing secret was saved.
- **Two machines:** Engram Git Sync between the test machines; cloud mode stays off.
- **Instruction block** for every project's `AGENTS.md` (one text, all platforms): *use the memory tool to recall context at start; save a three-line summary at the end; never save secrets; decisions go to the repository.*

## 6. Token and Cost Policy

1. **Right model per tier** (ADR-020): helpers on the cheap model, the session model for the work, escalation only for the subagents marked `escalation`; no orchestration plugin; `CLAUDE_CODE_SUBAGENT_MODEL` unset.
2. **Right lane:** lane S does not run brainstorming or subagents.
3. **Load little:** `base` + one profile; MCP servers off unless the task needs them; CLI tools (`git`, `gh`, `docker`) instead of MCP servers.
4. **Fresh session per task;** carry state through Engram, not long histories.
5. **Context commands:**

| Platform | See usage | Shrink context |
|----------|-----------|----------------|
| Claude Code | `/context`, `/usage` | `/compact`, `/clear` |
| OpenCode 2 | Session view, MOD-010 | Built-in compaction; new session |
| Codex CLI | `/status` | `/compact`; `AGENTS.md` under 32 KiB |
| Gemini CLI | `/stats` | `/compress`; short `GEMINI.md` |
| Grok Build | Usage page | Few always-applied rules |

6. **Measure:** `ccusage daily --offline` (UTL-037, `DO_NOT_TRACK=1`) across platforms; record a baseline for each of the eight workflows in the first Phase 8 month.
7. **Monthly review:** compare with the baseline; look for red flags — sessions that compact more than once, skills loaded but unused, MCP servers always on, lane L used for lane S tasks.

Token savings are measured, never assumed (RPT-011 §4).

## 6a. Subagents (ADR-019)

A subagent takes one narrow task, works in its own context and returns a short result, so the main session stays small.

| Moment | Delegate to | Tier (ADR-020) |
|--------|-------------|----------------|
| Understand | SAG-006 Code Explorer, SAG-008 Legacy Analyst, SAG-009 Docs Lookup, SAG-010 Search Specialist | helper / main |
| Plan | SAG-007 Code Architect, SAG-005 Builder Check, SAG-017 Architecture Critic | escalation / main |
| Build | Superpowers SAG-001 Implementer (lane L), SAG-021 Test Automator, SAG-016 Code Simplifier, SAG-022 Build Error Resolver | helper or main |
| Verify | SAG-002 and SAG-004 (Superpowers reviewers), SAG-012 to SAG-015, SAG-019, SAG-020; SAG-018 for security design | main / escalation |
| Record | SAG-023 Docs Drift Editor, SAG-024 Commit Reviewer (you still commit) | helper |

Rules:
- Lane S: no subagents. Lane M: one or two read-only helpers. Lane L: the Superpowers flow with its reviewers.
- Explorers and reviewers are read-only; only build and documentation subagents edit files.
- Codex CLI delegates only when asked: name the subagent in the prompt. Gemini CLI subagents cannot call other subagents.
- Agents (AGT) work as the main agent or as delegated helpers; subagents (SAG) only as helpers.

## 7. Models

- Paid provider (Claude): option C — `main` is the session model (Sonnet), `escalation` Opus, `helper` Haiku (ADR-020).
- Free or open-source models: options B and C are both rendered; choose one per case. OpenCode 2 with hosted free models (T-136, ADR-020): `main` Gemini 3.5 Flash-Lite (Gemini 3.6 Flash until 2026-12-08; switch to the fallback for heavy skills), `helper` Nemotron 3.5 Lightning on the `explore` subagent, `escalation` Nemotron 3 Ultra chosen by hand, fallback Nemotron 3.5 Super VL. Private repositories: local `ollama/gpt-oss-20b-cpu` (CPU only, slow; MDL-002). Gemini CLI: unknown until its test.
- Only one model available: option A as fallback.
- Every agent and subagent file says its tier and role in `Model assignment`; switching options changes one rendering table, not the files.
- Fallback when a quota ends: save to Engram → paid model, if any → free hosted model allowed for the repository → local model on a GPU workstation.
- Privacy: providers that may train on prompts never see educational, partner, client or private code (ADR-006).

## 8. Security Routine

| When | Do |
|------|----|
| Every commit | Gitleaks; domain checks |
| Every dependency change | OSV-Scanner (`--offline` for private repositories); `pip-audit` or `npm audit` when you need fixes or an SBOM |
| Before a web release | ZAP Baseline against the app running locally |
| By hand, own apps only | ZAP Full scan, Nuclei |
| Before installing a skill | SkillSpector scan |

## 9. Platform Cheat Sheet

| Platform | Start | Instruction file | Profile mechanism |
|----------|-------|------------------|-------------------|
| OpenCode 2 | `opencode` | `AGENTS.md` | Agents in `.opencode/agents/`; Tab switches |
| Claude Code | `claude` | `CLAUDE.md` → points to `AGENTS.md` | Project settings, skills, `/mcp` |
| Codex CLI | `codex` | `AGENTS.md` | `--profile <name>` |
| Gemini CLI | `gemini` (API key) | `GEMINI.md` → points to `AGENTS.md` | Project settings, `/extensions` |
| Grok Build (formerly Cursor) | Editor | `AGENTS.md` and `.cursor/rules/` | Rules |

## 10. Workflows

The eight reference workflows (new project, feature, data analysis, AI solution, ML training, review and security audit, free-only work, resuming after days) are in RPT-012 §5. Each one is the loop above with a profile and a lane.

## 11. Free-Only Day and Resuming

- **Free-only:** OpenCode 2 with a free model (OpenCode Zen free models or OpenRouter `:free`) or Gemini CLI with an API key, for public or personal code; Ollama on a GPU workstation for private code; lane S and M only; Engram carries state.
- **Resuming after days:** read `docs/status/` and the latest ADRs → `engram context <project>` → `git log --since=<last session>` → `/understand-diff` if much changed → short plan, approved before code.

## 13. How Usage Is Automated

Goal: the maintainer chooses *what* to do; the system applies the loop, the profile, the memory and the checks without reminders. Built in Phase 8 (T-128), only after each step has been run by hand once (ADR-007).

| What | How it becomes automatic | Where it lives | Platforms |
|------|--------------------------|----------------|-----------|
| The loop and the lanes | Superpowers skills trigger by themselves; the project `AGENTS.md` template states the loop and asks the agent to pick a lane (S, M, L) and say which | Superpowers (installed per platform); template in this repository | All five |
| Memory recall and save | Engram plugin: session tracking, memory protocol and recovery after compaction | `engram setup opencode`, Engram Claude Code plugin | OpenCode 2, Claude Code |
| | Same instruction block in `AGENTS.md`; Engram MCP tools | Template in this repository | Codex CLI, Gemini CLI, Grok Build |
| Profiles per project | `ai-dev start` reads the project's profiles (or the `--profile` value for that session) and writes their merged rendering (agent file, settings, rules) into the project scope, then launches the platform (ADR-023) | `scripts/` in this repository | All five |
| New project setup | `ai-dev new <name> --profiles <p1,p2>`: `AGENTS.md` and pointer files (`CLAUDE.md`, `GEMINI.md`, Grok Build rule in `.cursor/rules/`), `.gitignore` entries (`.ua/`), git hooks with the profile's checks | `scripts/` and templates in this repository | All five |
| Checks before each commit | Git hooks run Gitleaks, OSV-Scanner and the checks of every declared profile on the files that changed (ADR-015, ADR-023); a failure stops the commit | Project `.githooks/` from the template | Independent of the platform |
| Usage and cost reports | `ai-dev usage` wraps `ccusage --offline`; a weekly user timer writes a report | `scripts/`; the timer is installed by the system setup (outside this project) | All supported by ccusage |
| Memory sync between machines | Engram Git Sync at session start and end, run by `ai-dev start` and the Engram plugin | `scripts/`; Engram | Every machine |
| Weekly memory review | The weekly timer reminds; the review itself stays manual (it needs judgment) | System timer | — |

Stays manual on purpose: approving plans and commits, ZAP Full scans and Nuclei, choosing option B or C for free models, turning on a paid provider, anything that spends money or touches third-party systems.

## 12. Not Used in Phase 8

Obsidian (postponed), paid providers not chosen by the maintainer (ADR-020), orchestration plugins (Oh My OpenAgent, Compound Engineering plugin), Strix (rejected).
