# ADR-012 — OpenCode 2 as the OpenCode Target

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/platforms/PLT-001-opencode.md`, every resource file with an OpenCode compatibility row, setup automation (ADR-007)
- Amends: ADR-005 (the OpenCode target platform is OpenCode 2) and ADR-011 (resolves the OpenCode 1 or 2 question; PLG-014 rejected)
- Amended by: ADR-015 (2026-12-03): the recommended configuration adds `"formatter": true`; the checks per domain are listed in ADR-015.

---

## Context

OpenCode 2 is the main release line of OpenCode (`v2.0.0` tagged on 2026-09-11; `v2.4.4` was the latest tag on 2026-12-03). OpenCode 1 stays on the 1.x line, and upgrading is an explicit choice (`opencode upgrade --major`). The official migration guide lists three intentional breaking changes:

1. Plugins use a new API (`Plugin.define({ id, setup })`); OpenCode 1 plugin code does not run on OpenCode 2.
2. The server API and its clients have new contracts.
3. Terminal client settings move from layered `tui.json(c)` files to one global `~/.config/opencode/cli.json`.

Configuration files, agent definitions, command definitions, skills and other files in `.opencode/` keep working; OpenCode 2 normalizes OpenCode 1 field names in memory without rewriting the files. OpenCode 1 and 2 are no longer installed side by side by default and share the same configuration locations.

On 2026-12-02 the maintainer asked to stop using OpenCode 1, move to OpenCode 2 and keep OpenCode as one of the main environments of the project. This ADR records the compatibility review of everything adopted so far and the resulting decisions.

Sources (consulted on 2026-12-03): https://opencode.ai/docs/migrate-v1/, https://opencode.ai/docs/permissions/, https://opencode.ai/docs/config/, https://opencode.ai/docs/agents/, https://opencode.ai/docs/skills/, https://opencode.ai/docs/mcp-servers/, https://opencode.ai/docs/themes/, https://opencode.ai/docs/lsp/, https://opencode.ai/v2/docs/build/plugins/migrate-v1, https://opencode.ai/changelog, and the repositories of each component listed below.

---

## Alternatives

1. Keep OpenCode 1 as the target. Rejected: the maintainer is moving to OpenCode 2, and OpenCode 1 receives only 1.x maintenance.
2. Document both lines. Rejected: doubles every OpenCode instruction and keeps OpenCode 1 plugins in scope.
3. OpenCode 2 only; OpenCode 1 out of scope; OpenCode 1 notes in existing reports kept as history. **Chosen.**

---

## Decision

### 1. Target

From 2026-12-03, "OpenCode" as a target platform (ADR-005) means OpenCode 2.x. OpenCode 1 is out of scope: no component that works only on OpenCode 1 is adopted, and the setup automation (ADR-007) documents and installs OpenCode 2 only. Reports and reviews written before this ADR are not rewritten.

### 2. Compatibility review

Documented, not tested (ADR-005). Nothing below has been tested on a test machine (T-104).

| Layer | Result on OpenCode 2 | Evidence |
|-------|----------------------|----------|
| Instructions (`AGENTS.md`) | Unchanged; the `CLAUDE.md` fallback is kept, chosen per directory | Migration guide, Instructions |
| Skills (SKL) | Unchanged: `.opencode/skills/`, `.claude/skills/` and `.agents/skills/` are read in the project and the user scope | Skills documentation |
| Superpowers (ECO-002, ADR-001) | One plugin for OpenCode 1 and 2; needs OpenCode 2.0.4 or later and Superpowers v6.4.1 or later; OpenCode 2 has no todo tool by default, so Superpowers keeps the plan in a Markdown file | `obra/superpowers` `.opencode/INSTALL.md`, `docs/README.opencode.md` |
| ECC agents (AGT-010 to AGT-014) | The source's OpenCode package targets OpenCode 2.x; its configuration still uses OpenCode 1 keys, which OpenCode 2 normalizes | `affaan-m/ECC` `.opencode/README.md`, `.opencode/plugins/ecc-hooks.ts` |
| wshobson agents (11) and agency-agents (AGT-025) | Agent files keep working; the wshobson adapter writes the deprecated `permission:` field, which the setup automation converts to `permissions` | Agents documentation; `wshobson/agents` `tools/adapters/opencode.py` |
| Commands | Unchanged; `subtask` becomes `subagent`, and delegated commands run in the background | Migration guide, Commands |
| MCP servers (MCP) | Unchanged tools; servers move under `mcp.servers`, `enabled` becomes `disabled`; OpenCode 2 also reads the OpenCode 1 shape | Migration guide, `mcp`; MCP servers documentation |
| PLG-003 CC Safety Net | Ships OpenCode 1 and OpenCode 2 hosts | `kenryu42/claude-code-safety-net` `src/hosts/opencode/v2.ts` |
| PLG-004 Plannotator | Supported on OpenCode 2 with the `plugins` key; on OpenCode 2 it shows no toast or session URL | `backnotprop/plannotator` `apps/opencode-plugin/README.md` |
| PLG-005 Agent Notifications | One plugin for OpenCode 1 and 2 | `777genius/agent-notifications` `docs/opencode-notifications.md` |
| PLG-012 OpenCode Quota | Version 5 targets OpenCode 2 (version 4 is the OpenCode 1 line) | `slkiser/opencode-quota` README |
| PLG-013 OpenCode Dir Tree TUI | OpenCode 2 terminal plugin (version 0.5.1 is the OpenCode 1 line) | `aihaipeng/opencode-dir-tree-tui` README |
| PLG-014 OpenCode Light Themes | Uses the OpenCode 1 theme format (`defs`, `theme`); OpenCode 2 themes declare a `base` token tree and `light` or `dark` hue palettes, and the documentation does not say whether OpenCode 1 themes load | `fatihtoprakk/opencode-light-themes`; themes documentation |
| Language servers (LSP) | Not available: OpenCode 2 accepts and keeps `lsp` settings but does not run language servers, expose LSP tools or produce diagnostics | LSP documentation |

### 3. Component decisions

- **PLG-014 is rejected** (maintainer decision of 2026-12-03). OpenCode 2 native themes are used instead; a custom theme, if ever needed, is generated in the OpenCode 2 format with the theme tool.
- Minimum versions on OpenCode 2: Superpowers v6.4.1, OpenCode Quota version 5, the current OpenCode 2 line of OpenCode Dir Tree TUI.
- OpenAgentsControl (research-sources, T-120) stays out of scope until it supports OpenCode 2.

### 4. Recommended configuration

Documented, not tested. It applies the repository's rules (no commits, merges or pushes without approval; no exposure of secrets; no rewriting of remote history) to the OpenCode 2 permission model. Rules are evaluated in order and the last matching rule wins; OpenCode 2 starts from a base policy that allows everything and asks before reading `.env` files.

```jsonc
// ~/.config/opencode/opencode.jsonc (user scope)
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    // Secrets: never read or edit environment files (the base policy only asks)
    { "action": "read", "resource": "*.env", "effect": "deny" },
    { "action": "read", "resource": "*.env.*", "effect": "deny" },
    { "action": "read", "resource": "*.env.example", "effect": "allow" },
    { "action": "edit", "resource": "*.env", "effect": "deny" },
    { "action": "edit", "resource": "*.env.*", "effect": "deny" },
    // Restore the OpenCode 1 behavior: ask before leaving the project
    { "action": "external_directory", "resource": "*", "effect": "ask" },
    // Repository changes need the maintainer's approval
    { "action": "shell", "resource": "git commit *", "effect": "ask" },
    { "action": "shell", "resource": "git merge *", "effect": "ask" },
    { "action": "shell", "resource": "git push *", "effect": "ask" },
    { "action": "shell", "resource": "git tag -a *", "effect": "ask" },
    { "action": "shell", "resource": "git tag -d *", "effect": "ask" },
    { "action": "shell", "resource": "git reset --hard*", "effect": "ask" },
    { "action": "shell", "resource": "git branch -D *", "effect": "ask" },
    // Remote history is never rewritten from an agent session
    { "action": "shell", "resource": "git push *--force*", "effect": "deny" },
    { "action": "shell", "resource": "git push *--delete*", "effect": "deny" }
  ],
  "plugins": [
    "superpowers@git+https://github.com/obra/superpowers.git#v7.0.2"
  ]
}
```

- Pin Superpowers to a tag and update it on purpose: v7.0.2 was the latest tag on 2026-12-03; OpenCode 2 needs v6.4.1 or later.
- MCP servers go under `mcp.servers`. Credentials are passed with `{env:NAME}` in `environment` (local servers) or `headers` (remote servers) and are never written in a file of this repository (ADR-011).
- Agent files in `.opencode/agents/` use the OpenCode 2 fields (`description`, `mode`, `model`, `permissions`, `steps`, `hidden`, `disabled`); the Markdown body is the system prompt. The deprecated fields `tools`, `permission`, `prompt`, `temperature` and `maxSteps` are not written.
- `lsp` is not configured, because it has no effect. Agents get feedback from the project's lint, type check and test commands, recorded in the project's `AGENTS.md` or in a skill; Phase 5 (T-50) selects those tools per domain.
- `experimental.todo` stays off (default), matching the tested Superpowers mapping for OpenCode 2.
- The theme is chosen in `~/.config/opencode/cli.json` (`theme.name`); the native themes are used.
- CC Safety Net (PLG-003) adds command-level protection on top of these rules.

### 5. Workstation migration

- The **OpenCode Agent Skills** plugin listed in `research/research-environment.md` is not needed: skills are native, and its OpenCode 1 code does not load on OpenCode 2. It is removed during the migration.
- **Engram**, listed as a custom MCP server and plugin, matches `Gentleman-Programming/engram` (persistent memory: MCP server plus OpenCode plugin). Its `engram.ts` supports OpenCode 1.18.29 or later and OpenCode 2.x with one default export, so it is kept and reinstalled with `engram setup opencode`. `nagisanzenin/engram` is a different product (a learning tutor) and does not replace it. The installed product is to be confirmed on the test machines.
- Custom agents in `~/.config/opencode/agents/` keep working; they are rewritten with the OpenCode 2 fields during the migration.
- Migration steps belong to the setup hub (T-123) and the migration task (T-127); none is automated until tested (ADR-007).

---

## Consequences

### Positive

- One OpenCode line to document, install and maintain.
- Every adopted skill, agent, MCP server and cross-environment tool has documented OpenCode 2 support.
- The permission model can enforce the repository's approval and secret rules.

### Negative

- No language server diagnostics on OpenCode 2 until it ships an LSP runtime.
- Session sharing is discontinued, and OpenCode 1 plugins written by others need their OpenCode 2 versions.
- PLG-014 is lost; light themes depend on OpenCode 2 native themes.

---

## Related Decisions

- ADR-001 — Primary Ecosystem (Superpowers)
- ADR-005 — Multi-Platform Component Model (amended by this ADR)
- ADR-007 — Platform Setup Automation in This Repository
- ADR-011 — Plugin, MCP Server and Mod Layer (amended by this ADR)
