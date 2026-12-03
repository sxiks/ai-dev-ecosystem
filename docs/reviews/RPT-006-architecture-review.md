# Architecture Review Report

Report ID: RPT-006

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-03

Reviewer: Repository Maintainer

Related Research Report:

- RPT-006-additional-references.md

Related ADRs:

- ADR-010 — Skill Layer Composition
- ADR-011 — Plugin, MCP Server and Mod Layer
- ADR-016 — Prefixes for References and Prompts

---

# Objective

Review Phase 6 and decide which additional references become components, references or prompts.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Selection | Approved as proposed on 2026-12-03 |
| Prefixes for references and prompts | `REF-NNN` and `PRM-NNN` (ADR-016) |

---

# Selected Resources

| Resource | Decision | Conditions and reasons |
|----------|----------|------------------------|
| SKL-054 shadcn/ui skill | Adopted | UI/UX design and frontend; projects that use shadcn/ui |
| MCP-026 shadcn MCP server | Adopted | On OpenCode 2 the entry is written by hand under `mcp.servers` |
| MCP-027 OpenAI Docs MCP | Selective | When working on Codex CLI or OpenAI APIs; no key |
| SKL-055 OpenAI Docs skill | Selective | With MCP-027 |
| REF-001 Lucide | Reference | Icon library used by projects; default of shadcn/ui |
| REF-002 Awesome Claude, REF-003 Awesome Claude Code | Reference | Discovery sources for the source intake flow; REF-003 is CC BY-NC-ND (link only) |
| REF-004 Post-mortems | Reference | Reading material; no license (link only) |
| REF-005 OpenAI API documentation | Reference | Source of PLT-003; input for the models layer (T-121) |
| PRM-001 prompts.chat | Reference | Plugin and MCP server depend on the hosted service |
| Trending GitHub page (Notion) | Not researched | Not reachable; can be sent as text |

---

# Review Status

Accepted on 2026-12-03. Phase 6 is closed (version 0.7.0).
