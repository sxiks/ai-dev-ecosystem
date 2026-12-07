# ADR-018 — Optimization Phase (Phase 9)

- Status: Accepted
- Date: 2026-12-07
- Decision Makers: Repository Maintainer
- Category: Process
- Scope: `research/research-roadmap.md`, `docs/status/project-status.json`, T-130 to T-134
- Amends: ADR-014 (the roadmap ended with Phase 8)

---

## Context

After Phase 8 the ecosystem selected in Phases 1 to 7 is installed and tested on the test machines. The maintainer wants a phase that turns that working environment on the repository itself: optimize its architecture, documentation, scripts, automation and workflows, and make the catalog of tools and skills easy to consult on GitHub (request of 2026-12-07).

---

## Alternatives

1. Do the improvements inside Phase 8. Rejected: Phase 8 installs and tests; mixing in refactoring would make its results hard to judge.
2. Leave improvements to occasional tasks. Rejected: no common goal, no review, no measure of quality.
3. A separate Phase 9 after Phase 8, using the installed environment (profiles, agents, skills, checks) on this repository. **Chosen.**

---

## Decision

1. **Phase 9 — Optimization** is added after Phase 8. It starts when Phase 8 has a tested base environment.
2. Its tasks:
   - T-130: architecture review of the repository (structure, ADR set, status model, folder layout) with the review agents;
   - T-131: documentation quality pass with the `docs` profile (SKL-056 to SKL-061, `vale`, `markdownlint-cli2`): duplication, outdated text, readability;
   - T-132: scripts — refactoring, tests and checks (`pytest`, ShellCheck, Ruff) and a continuous-integration run of the existing validators;
   - T-133: automation and workflows — improve the flows of `docs/project/automation-flows.md` and the usage automation (T-128) with what Phase 8 measured;
   - T-134: catalog consultation on GitHub — views of tools, skills and other resources by domain, platform and profile, rendered as Markdown in the repository and linked from the README.
3. The rules of the project apply unchanged: one change at a time with the maintainer's approval; no commit, merge, push or tag without it; no AI attribution in commits.
4. The catalog stays inside the repository as Markdown. Publishing it with GitHub Pages or any other public site needs the maintainer's express authorization (standing rule against exposing the dashboard through GitHub Pages).

---

## Consequences

### Positive

- The environment built by the project is used on the project itself, which also tests it.
- Tools and skills become easy to find on GitHub without a separate site.

### Negative

- One more phase before the repository is considered complete.
- Results depend on Phase 8: untested components are not used in Phase 9.

---

## Related Decisions

- ADR-007 — Platform Setup Automation in This Repository
- ADR-014 — Setup Phase and Automation Flows in the Roadmap (amended)
- ADR-017 — Repository Map
