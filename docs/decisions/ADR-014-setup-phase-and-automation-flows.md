# ADR-014 — Setup Phase and Automation Flows in the Roadmap

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Process
- Scope: `research/research-roadmap.md`, `docs/status/project-status.json`, T-104, T-122, T-123, T-125, T-127
- Amends: AD-1 (seven research phases, 2026-11-13)
- Amended by: ADR-018 (Phase 9, 2026-12-07)
- Amended by: ADR-022 (2026-12-07): test machines instead of named personal machines.

---

## Context

The roadmap ended with Phase 7 (final recommendation per platform). The setup work that is the project's main goal (ADR-007) and the design of the automation flows had tasks (T-123, T-125, T-127, T-104 and T-122) but no phase, so nothing in the roadmap guaranteed that they would be carried out. On 2026-12-03 the maintainer decided to research Phase 5 first and to leave the migration to OpenCode 2 for the final setup of the whole project.

---

## Decision

1. **Phase 8 — Setup and Migration** is added after Phase 7. It brings together:
   - T-127: migration of the test machines to OpenCode 2 (ADR-012);
   - T-123: setup steps for every target platform;
   - T-104: real compatibility tests;
   - T-125: setup automation in `scripts/` (ADR-007).
   Its outcome is a tested setup on the test machines, recorded in `docs/setup/`, and automation of the tested steps. Rules of ADR-007 apply unchanged: only tested steps are automated, and nothing runs without the maintainer.
2. **T-122 moves into Phase 5**, part 4 (workflows): Phase 5 designs the source intake, phase research and agent-based development flows. The models update flow waits for T-121.
3. Phase 5 is delivered in two iterations: methodologies and utilities, then language servers, workflows and domain coverage (RPT-005).

---

## Consequences

### Positive

- Every task of the setup goal has a phase, and the migration to OpenCode 2 happens once, with the final set of components.

### Negative

- The OpenCode 1 installation on the test machines stays as it is until Phase 8.

---

## Related Decisions

- ADR-007 — Platform Setup Automation in This Repository
- ADR-012 — OpenCode 2 as the OpenCode Target
