# ADR-011 — Plugin, MCP Server and Mod Layer

- Status: Accepted
- Date: 2026-12-02
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/plugins/`, `sources/mcps/`
- Amended by: ADR-013 (2026-12-03): mods have their own folder and prefix (`sources/mods/`, `MOD-NNN`).
- Amended by: ADR-012 (2026-12-03): OpenCode means OpenCode 2, which resolves the OpenCode 1 or 2 question below; PLG-014 rejected. The text below is kept as decided.

---

## Context

Phase 4 researched plugins, MCP servers and, by the maintainer's decision of 2026-12-02, mods (`research/reports/RPT-004-plugins-mcps-mods.md`). Mods are plugins that run code inside Claude Code with the user's permissions; OpenCode 2 has its own interface plugins; Codex CLI, Cursor and Gemini CLI offer hooks but no interface API. MCP servers are configured by all five target platforms.

---

## Alternatives

1. Claude Code only. Rejected: the project targets five platforms (ADR-005).
2. Only components that run on every platform. Rejected: the maintainer asked to keep interface mods for Claude Code and OpenCode.
3. Cross-platform components first, platform-specific interface mods paired by function between Claude Code and OpenCode, and MCP servers per domain. **Chosen.**

---

## Decision

### 1. Component types

| Type | Recorded in | Portability rule |
|------|-------------|------------------|
| Cross-environment tools (guards, review, notifications) | `sources/plugins/` | Preferred for behavior that every platform needs |
| Interface mods | `sources/plugins/`, marked Claude Code mod or OpenCode plugin | Paired by function between Claude Code and OpenCode; gaps recorded |
| Claude Code plugins | `sources/plugins/` | Claude Code only unless the resource file shows otherwise |
| MCP servers | `sources/mcps/` | Configured on every platform; one or more per development domain |

Mods are plugins and are recorded in `sources/plugins/`; no separate category is created.

### 2. Rules

- Licenses: OSI-approved. Copyleft licenses (GPL, AGPL) are allowed for tools used unchanged; the resource file records the license.
- Mods and plugins run with the user's permissions: their source is reviewed before installation (on Claude Code, with `claude plugin validate`), and lower access levels are preferred for the same function.
- Components that add AI attribution to commits, pull requests or issues are not adopted (commit rule of this repository).
- MCP credentials come from environment variables, scoped to the minimum, and are never stored in this repository.
- Behavior mods are carried to other platforms through cross-environment tools or as each platform's hooks or plugins; interface mods are not ported to platforms without an interface API.
- Compatibility stays `Not Verified` or documented until tested (ADR-005); installation belongs to the setup automation (ADR-007).

### 3. Selected components

Listed in `docs/reviews/RPT-004-architecture-review.md` (Selected Components): three cross-environment tools, six interface functions for Claude Code with their OpenCode equivalents where they exist, six official Claude Code plugins, and fifteen MCP servers across the ten domains.

---

## Consequences

### Positive

- Safety and review behavior is the same on every platform through cross-environment tools.
- Interface customization is available on both Claude Code and OpenCode, with the gaps written down.

### Negative

- Mods and plugins are executable code with broad access; every installation needs a review.
- Several OpenCode plugins target OpenCode 1; the V1 or V2 decision (T-123) affects them.

---

## Related Decisions

- ADR-005 — Multi-Platform Component Model
- ADR-007 — Platform Setup Automation in This Repository
- ADR-009 — Development Domain Coverage
- ADR-010 — Skill Layer Composition
- ADR-012 — OpenCode 2 as the OpenCode Target (amends this ADR)
- ADR-013 — Mods as Their Own Layer (amends this ADR)
