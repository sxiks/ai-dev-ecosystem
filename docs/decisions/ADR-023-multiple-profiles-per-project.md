# ADR-023 — Multiple Profiles per Project

- Status: Accepted
- Date: 2026-12-07
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `docs/project/usage-guide.md` (sections 0, 3, 4 and 13), the `ai-dev` launcher (T-128), the project template, RPT-012 section 2
- Amends: RPT-012 section 2 (one domain profile at a time)

---

## Context

RPT-012 and the usage guide described each project with one domain profile (`ai-dev new <name> --profile <p>`) and allowed a second profile only for a single task. Real projects mix domains: a web store needs `backend`, `frontend`, `ui` and, for reviews, `security`. On 2026-12-07 the maintainer asked for profiles that can be combined and changed within the same project.

Platforms load only the name and description of each skill until a task needs it (progressive disclosure), so making the skills of several profiles available costs little context. Agents, subagents and MCP servers cost more: agent descriptions sit in the prompt and MCP servers run as processes and add tools.

---

## Alternatives

1. One profile per project. Rejected: limits mixed projects.
2. Every profile in every project. Rejected: loads agents and MCP servers that the work does not need.
3. Several profiles declared per project, skills of all of them available, agents and MCP servers activated per session. **Chosen.**

---

## Decision

1. A project declares a list of profiles in a project file written by `ai-dev new <name> --profiles <p1,p2,...>`; `ai-dev profile add <p>` and `ai-dev profile remove <p>` change it later. `base` is always included.
2. The skills of all declared profiles are available in the project.
3. Agents, subagents and MCP servers are activated per session: `ai-dev start` uses the project's profiles by default, and `ai-dev start --profile <p>` (or several, comma-separated) focuses a session on part of them. Changing the focus means starting again with another value; nothing is reinstalled.
4. Git hooks run the checks of every declared profile on the files that changed (for example Ruff on Python files, ESLint on JavaScript files).
5. How a profile is rendered on each platform does not change (usage guide section 3).

---

## Consequences

### Positive

- One project can use backend, frontend, UI and security without switching projects.
- Each session loads only the agents and MCP servers it needs.

### Negative

- The launcher has to merge several profiles into one rendering per platform (T-128).
- Two profiles may bring overlapping agents; the rendering keeps one per role (ADR-008, ADR-019).

---

## Related Decisions

- ADR-007 — Platform Setup Automation in This Repository
- ADR-019 — Subagent Layer
- ADR-020 — Model Assignment by Provider
