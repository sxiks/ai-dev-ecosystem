# ADR-013 — Mods as Their Own Layer

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/mods/`, `sources/plugins/`, `scripts/build_catalog.py`, `docs/project/concepts.md`
- Amends: ADR-011 (mods were recorded as plugins)

---

## Context

ADR-011 recorded mods in `sources/plugins/` with `PLG-NNN` IDs. With twelve mods adopted in Phase 4 and more proposed on 2026-12-03 (RPT-004, Iteration 2), the maintainer could not see the mods as such in the catalog or the panel, and asked for a prefix of their own.

---

## Alternatives

1. Keep `PLG-NNN` and show mods as a group only in the catalog. Rejected by the maintainer.
2. Give mods their own folder and prefix. **Chosen.**

---

## Decision

1. A mod is a plugin that changes a platform's own interface or behavior (themes, panes, bands, hooks on tool calls and prompts), as defined in ADR-011. Mods are recorded in `sources/mods/` with IDs `MOD-NNN`.
2. The twelve mods recorded by ADR-011 are renumbered without changing their content:

| Former ID | New ID | Resource |
|-----------|--------|----------|
| PLG-003 | MOD-001 | CC Safety Net |
| PLG-004 | MOD-002 | Plannotator |
| PLG-005 | MOD-003 | Agent Notifications |
| PLG-006 | MOD-004 | token-weather |
| PLG-007 | MOD-005 | blast-radius |
| PLG-008 | MOD-006 | replay-theater |
| PLG-009 | MOD-007 | Flightdeck |
| PLG-010 | MOD-008 | Claude Code Filetree |
| PLG-011 | MOD-009 | Theme Examples |
| PLG-012 | MOD-010 | OpenCode Quota |
| PLG-013 | MOD-011 | OpenCode Dir Tree TUI |
| PLG-014 | MOD-012 | OpenCode Light Themes (rejected, ADR-012) |

3. Plugins keep their IDs. Freed `PLG` numbers are not reused; new plugins continue from `PLG-021`.
4. Reports, reviews and ADRs written before this ADR keep the former IDs in their text; the table above and `docs/README.md` (Former Locations) resolve them.
5. The rules of ADR-011 for mods (licenses, source review before installing, no AI attribution, interface mods paired between Claude Code and OpenCode when an equivalent exists) are unchanged.

---

## Consequences

### Positive

- Mods are visible as a layer in the catalog, the indexes and the panel.

### Negative

- Twelve files renamed; older documents use the former IDs.

---

## Related Decisions

- ADR-011 — Plugin, MCP Server and Mod Layer (amended by this ADR)
- ADR-012 — OpenCode 2 as the OpenCode Target
