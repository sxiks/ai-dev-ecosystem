# ADR-016 — Prefixes for References and Prompts

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/references/`, `sources/prompts/`, `docs/project/concepts.md`, `scripts/new_resource.py`, `scripts/build_catalog.py`
- Amended by: ADR-019 (2026-12-07): `sources/subagents/` holds resources and uses the prefix `SAG`.

---

## Context

`sources/references/` and `sources/prompts/` existed without an ID prefix (`docs/project/concepts.md`). Phase 6 (RPT-006) records documentation, directories, reading lists, a library used by projects and a prompt library.

---

## Decision

1. References use `REF-NNN` in `sources/references/`: documentation, directories, reading lists and libraries that projects use but agents do not install.
2. Prompts use `PRM-NNN` in `sources/prompts/`: prompt libraries and reusable prompts.
3. Both follow the resource file rules (ADR-004, ADR-005). A directory or list is a discovery source: its entries are researched in their phase before any decision. Content under licenses that forbid adaptation (for example CC BY-NC-ND) or without a license is linked, never copied.
4. `sources/learning/` and `sources/subagents/` keep no prefix until they hold resources.

---

## Consequences

### Positive

- Every layer that holds resources has an ID prefix, and the catalog lists references and prompts.

### Negative

- None.

---

## Related Decisions

- ADR-004 — Resource Lifecycle and Status Vocabulary
- ADR-013 — Mods as Their Own Layer
