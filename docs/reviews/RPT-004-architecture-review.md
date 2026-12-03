# Architecture Review Report

Report ID: RPT-004

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-02

Reviewer: Repository Maintainer

Related Research Report:

- RPT-004-plugins-mcps-mods.md

Related ADRs:

- ADR-005 — Multi-Platform Component Model
- ADR-009 — Development Domain Coverage
- ADR-011 — Plugin, MCP Server and Mod Layer

---

# Objective

Review the Phase 4 research and decide which plugins, MCP servers and mods the project adopts, and how mods are carried to other platforms.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Mods | Added to Phase 4, renamed "Plugins, MCP Servers and Mods" (2026-12-02) |
| Mod scope | Claude Code mods, Claude desktop app mods and community equivalents; the whole ecosystem when compatible between platforms, plus interface mods for Claude Code and OpenCode |
| Selection | Approved on 2026-12-02 (section Selected Components) |
| GPL-3.0 (agent-notifications) | Included: OSI-approved; no obligation when used unchanged |

---

# Selected Components

## Mods and plugins between platforms

| ID | Component | Platforms (documented) | License |
|---|---|---|---|
| PLG-003 | CC Safety Net | Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode | MIT |
| PLG-004 | Plannotator | Claude Code, Codex CLI, Gemini CLI, OpenCode, Cursor | MIT or Apache 2.0 |
| PLG-005 | Agent Notifications | Claude Code, Codex CLI, OpenCode, Gemini CLI, Cursor | GPL-3.0 |

## Interface mods (Claude Code and OpenCode)

| Function | Claude Code | OpenCode |
|---|---|---|
| Context and usage | PLG-006 `token-weather` | PLG-012 `opencode-quota` |
| Risky command preview | PLG-007 `blast-radius` | Covered by PLG-003 without preview |
| Replay of edits | PLG-008 `replay-theater` | Gap |
| Session dashboard | PLG-009 Flightdeck | Gap |
| File tree | PLG-010 Filetree | PLG-013 `opencode-dir-tree-tui` |
| Themes | PLG-011 `theme-examples` | PLG-014 `opencode-light-themes` and native themes |

## Official Claude Code plugins

PLG-015 `pyright-lsp`, PLG-016 `typescript-lsp`, PLG-017 `security-guidance`, PLG-018 `hookify`, PLG-019 `claude-md-management`, PLG-020 `session-report`. PLG-001 (the marketplace) becomes selective.

## MCP servers

| Domain | Servers |
|---|---|
| Cross-cutting | MCP-004 Sequential Thinking, MCP-012 Filesystem |
| Backend | MCP-013 Git, MCP-015 MCP Toolbox for Databases |
| UI/UX design and frontend | MCP-005 Playwright, MCP-014 Chrome DevTools |
| Cybersecurity | MCP-019 Semgrep |
| AI engineering | MCP-006 Context7 |
| Machine learning and data analysis | MCP-017 Jupyter, MCP-016 DuckDB / MotherDuck |
| Data engineering | MCP-018 dbt, MCP-016 DuckDB / MotherDuck |
| DevOps and infrastructure | MCP-007 GitHub, MCP-020 Docker MCP Gateway, MCP-021 Kubernetes |
| Mobile | MCP-022 Mobile MCP |

## References and exclusions

- Reference: PLG-002 claude-mem, the Codex plugin for Claude Code, claude-octopus, Obscura, Anthropic's built-in mods (readable, "All rights reserved").
- Excluded: `matcra587/claude-themes` (no license), the OpenCode plugin "PR Auto-Signature" (adds AI attribution to commits and pull requests).

---

# Source Evaluation

The KES per source was not calculated in this review: author and star counts were not available for most of the 34 sources (shallow clones, no API access). Components were chosen by function, license, activity and access level. The calculation is recorded as open task T-126.

---

# Repository Impact

- `docs/decisions/ADR-011-plugin-mcp-mod-layer.md`
- `sources/plugins/`: PLG-001 and PLG-002 updated, PLG-003 to PLG-020 created (mods are plugins and are recorded here)
- `sources/mcps/`: MCP-004 to MCP-007 updated, MCP-012 to MCP-022 created
- `research/research-roadmap.md`: Phase 4 renamed "Plugins, MCP Servers and Mods"

---

# Review Status

Research Validated

Architecture Approved

Ready for Knowledge Base Update

# Iteration 2 Addendum (2026-12-03)

Decisions taken by the maintainer on 2026-12-03 for RPT-004, Iteration 2: mods get their own prefix (ADR-013); the proposed selection is approved, and references are recorded as resource files too; AgentReach means `bojieli/agentreach`.

| Decision | Resources |
|----------|-----------|
| Adopted mods | MOD-013 secret-guard, MOD-014 Recording Mode, MOD-015 Collision Guard, MOD-016 Goal Meter, MOD-017 mission-control, MOD-018 usage-meter, MOD-019 md-preview |
| Selective mod | MOD-020 Ponytail: one minimalism ruleset per session, Ponytail or SKL-001 |
| Reference mods | MOD-021 Cache Keeper (keep-warm pings cost tokens), MOD-022 context-bar, MOD-023 rulebook-guard, MOD-024 next-steps, MOD-025 where-am-i, MOD-026 session-saver, MOD-027 agent-radar, MOD-028 heatmap, MOD-029 cache-clock |
| Adopted plugins | PLG-021 CLI-Anything, PLG-022 AgentReach |
| Reference plugin | PLG-023 Agent-Reach (Panniantong) |
| Adopted utility | UTL-006 SkillSpector |
| Reference utility | UTL-007 FreeLLMAPI (Models layer pending, T-121) |
| Reference MCP servers | MCP-023 ThinkUI, MCP-024 21st.dev Magic MCP, MCP-025 Bencho |
| Excluded | Franchise themes (third-party intellectual property), games and media mods, mods tied to OpenAI or external accounts, `prayer-times`, Oversight Supply, HorizonX, Abacus AI Agent, RelevX resources; Outclass and Shipframe not identified |

Recorded for Phase 6: shadcn/ui and Lucide.
