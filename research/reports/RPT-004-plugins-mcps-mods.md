# RPT-004 — Plugins, MCP Servers and Mods

**Phase 4 of 7 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** plugins, MCP servers and mods for the ten development domains of ADR-009, and the portability of mods between platforms. Mods were added to this phase by the maintainer on 2026-12-02: Claude Code mods, Claude desktop app mods and community equivalents, including interface mods that only exist on Claude Code and OpenCode.
**Out of scope:** utilities, methodologies and LSP research beyond the language-server plugins (Phase 5).

**Research date:** 2026-12-02

---

## 1. Method

- Official documentation: Claude Code mods (`code.claude.com/docs/en/plugins/mods/overview`), OpenCode V1 and V2 plugins (including V2 TUI plugins), and the hooks of Codex CLI, Cursor and Gemini CLI.
- Clones of 34 repositories at the commits listed below (shallow clones; author counts not measured).
- The community catalogue `karanb192/awesome-claude-code-mods` (data scanned on 2026-12-01 with Claude Code 2.1.333): 11,139 entries with the events each mod handles, the calls it makes, what it draws, its license, its activity and an access level reported by Claude Code's validator.
- The `awesome-opencode` list: 96 plugins and 1 theme collection.
- Star counts were not measured: the GitHub API was not available from the research environment.

## 2. Mods

### 2.1 What a mod is

A Claude Code mod is a plugin made of JavaScript or TypeScript event handlers that run inside Claude Code; each handler can observe, rewrite or answer an event (tool call, prompt, turn, interface drawing). Mods can draw panes and bands, redraw parts of the interface, step into tool calls and requests, and add commands that run without a Claude turn. They run in the terminal, the desktop app's Code tab and the VS Code extension; in `claude -p` and cloud sessions the hooks run but nothing is drawn. Mods are not sandboxed: they act with the user's permissions, can read secrets and can approve tool calls; `claude plugin validate` lists what a mod handles and calls before installing it.

The desktop app adds themes through the same mod system (window backdrops). In Cowork, hooks run but drawn elements do not appear (reported limitation).

### 2.2 The ecosystem in numbers (community catalogue, 2026-12-01)

| Measure | Value |
|---|---|
| Entries | 11,139 (9,561 mods, 895 duplicates, 444 test fixtures, 232 catalogs, 7 built-in) in 4,982 repositories |
| Function (mods) | 6,982 draw interface; 1,355 guard or rewrite tool calls; 369 commands; 366 prompt changes; 61 themes; 428 lifecycle or other |
| Access level (all entries) | 969 draw and remember only; 2,932 read; 5,815 write or run processes; 1,252 use the network; 171 unknown |
| License (all entries) | 7,948 MIT; 258 Apache 2.0; 2,583 without license; 276 not asserted; a few GPL, AGPL and others |
| OSI license, active since 2026-10-15 and validated | 4,369 mods |

Observations: copying is common (about 30 copies of the official `token-weather` sample), so originals were preferred; most mods can write files or run processes, so access level was part of the selection; Anthropic's built-in mods are readable in the Claude Code repository, whose license is "All rights reserved", so they are references, not components.

### 2.3 OpenCode interface plugins

OpenCode V1 plugins are JavaScript or TypeScript modules with hooks such as `tool.execute.before` and `tool.execute.after`, plus TUI events (toast, prompt append, command execute). OpenCode 2 replaces that API (beta) and adds TUI plugins with commands, routes, slots, Markdown renderers, notifications and local state, and an experimental GUI part for OpenCode Desktop. Interface mods can therefore exist on Claude Code and on OpenCode 2, and on no other target platform. A reported OpenCode 1 issue: `tool.execute.before` does not intercept tool calls of subagents started with the task tool.

### 2.4 Portability

| Mod function | Claude Code | OpenCode | Codex CLI | Cursor | Gemini CLI |
|---|---|---|---|---|---|
| Guard or rewrite tool calls | Mod (`tool.call`) or settings hooks | Plugin hooks (V1) or transforms (V2) | Hooks (`PreToolUse`), reviewed and trusted per hook | Hooks (for example `beforeShellExecution`); can load Claude Code hooks | Hooks |
| Change prompts | Mod (`prompt.submit`) | Partial (chat transforms) | `UserPromptSubmit` hook | `beforeSubmitPrompt` hook | Not verified |
| Commands and tools | Mod (`command.run`) | Plugin tools and commands | Skills and plugins | Plugins | Extensions |
| Interface (panes, bands, spinner) | Mod (`ui.render`) | OpenCode 2 TUI plugins (slots, routes, notifications) | No | No | No |
| Themes | Desktop backdrops (mod) | Native themes | No | No | No |

Conclusion: behavior mods port well, either through tools that support several platforms or by rewriting them as each platform's hooks or plugins. Interface mods exist only on Claude Code and OpenCode 2. Gaps on OpenCode: a replay of last-turn edits and a live session dashboard.

### 2.5 Mod candidates

| Function | Claude Code | OpenCode | Cross-environment |
|---|---|---|---|
| Destructive command and secret guard | `blast-radius` (official sample, Apache 2.0) | — | CC Safety Net (MIT): Claude Code, Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode |
| Plan and code review | — | — | Plannotator (MIT or Apache 2.0): Claude Code, Codex, Gemini CLI, OpenCode, Pi and others |
| Notifications | — | — | agent-notifications (GPL-3.0): Claude Code, Codex, OpenCode, Gemini CLI, Cursor |
| Context and usage | `token-weather` (official sample) | `opencode-quota` (MIT) | — |
| Replay of edits | `replay-theater` (official sample) | Gap | — |
| Session dashboard | Flightdeck (MIT, read-only) | Gap | — |
| File tree | Filetree (MIT, broad access) | `opencode-dir-tree-tui` (MIT, OpenCode 2) | — |
| Themes | `theme-examples` (official, Apache 2.0) | Native themes and `opencode-light-themes` (MIT) | — |

Excluded: `matcra587/claude-themes` (no license file); the OpenCode plugin "PR Auto-Signature" (adds an AI model signature to pull requests, issues and commits, against this repository's commit rule).

## 3. Plugins

| Source | Commit | License | Finding |
|---|---|---|---|
| anthropics/claude-plugins-official | `e599fbc` | Apache 2.0 | Official marketplace: language-server plugins, review, security, hooks, project memory, themes and others. Selected: `pyright-lsp`, `typescript-lsp`, `security-guidance`, `hookify`, `claude-md-management`, `session-report`, `theme-examples`. Review plugins (`code-review`, `pr-review-toolkit`) overlap with Superpowers and the adopted reviewers |
| thedotmack/claude-mem | `09f100c` | Apache 2.0 | Persistent memory; promotes a cloud sync service; overlaps with the installed Engram MCP. Reference |
| openai/codex-plugin-cc | `db52e28` | Apache 2.0 | Runs Codex from Claude Code; needs an OpenAI plan or API key. Reference |
| nyldn/claude-octopus | (RPT-002, I3.2) | MIT | Several model providers for reviews; reference |

## 4. MCP Servers

| Domain | Server | Repository · commit | License |
|---|---|---|---|
| Cross-cutting | Sequential Thinking (installed), Filesystem (installed, open issue) | modelcontextprotocol/servers · `b502fd9` | MIT and Apache 2.0 (licensing transition) |
| Backend | Git | modelcontextprotocol/servers · `b502fd9` | MIT and Apache 2.0 |
| Backend | MCP Toolbox for Databases | googleapis/genai-toolbox · `bc25392` | Apache 2.0 |
| AI engineering, cross-cutting | Context7 (installed) | upstash/context7 · `41dfa8d` | MIT |
| DevOps, cross-cutting | GitHub (installed) | github/github-mcp-server · `9b7b200` | MIT |
| Frontend, UI/UX design | Playwright (installed) | microsoft/playwright-mcp · `1c32920` | Apache 2.0 |
| Frontend | Chrome DevTools | ChromeDevTools/chrome-devtools-mcp · `7f09037` | Apache 2.0 |
| Data analysis | DuckDB / MotherDuck | motherduckdb/mcp-server-motherduck · `181ad17` | MIT |
| Data analysis, machine learning | Jupyter | datalayer/jupyter-mcp-server · `6067a87` | BSD 3-Clause |
| Data engineering | dbt | dbt-labs/dbt-mcp · `7c7e29e` | Apache 2.0 |
| Cybersecurity | Semgrep | moved into `semgrep/semgrep`; `semgrep/mcp` (`cade782`, MIT) is deprecated | Main repository license not verified |
| DevOps | Docker MCP Gateway | docker/mcp-gateway · `4b5180c` | MIT |
| DevOps | Kubernetes | containers/kubernetes-mcp-server · `3f974ad` | Apache 2.0 |
| Mobile | Mobile MCP | mobile-next/mobile-mcp · `d1e9469` | Apache 2.0 |

Reference: Obscura (`afe4270`, Apache 2.0) overlaps with Playwright MCP and has a stealth mode. The five target platforms configure MCP servers (PLT-001 to PLT-005), so MCP servers are the most portable component type.

## 5. Security Notes

- Mods and plugins run with the user's permissions and are not sandboxed; review the source and, on Claude Code, `claude plugin validate` before installing.
- Prefer low access levels for interface mods; Filetree has broad access according to the catalogue scan.
- Credentials for MCP servers (databases, GitHub, Kubernetes) come from environment variables and are scoped to the minimum.
- Plugins that add AI attribution to commits or pull requests are excluded.

## 6. Gaps

- OpenCode lacks equivalents for edit replay and a live session dashboard.
- KES per source was not calculated in this phase: community data (authors and stars) was not available for most sources.
- Several OpenCode plugins document only OpenCode 1; their behavior on OpenCode 2 depends on the V1 or V2 decision (T-123).

## 7. Sources Consulted

- https://code.claude.com/docs/en/plugins/mods/overview; https://claude.com/blog/claude-code-mods
- https://opencode.ai/docs/plugins; https://opencode.ai/docs/build/plugins/cli; https://opencode.ai/v2/docs/build/plugins/migrate-v1
- https://developers.openai.com/codex/hooks; https://cursor.com/docs/hooks; https://geminicli.com/docs/hooks/reference/
- Clones: anthropics/claude-code-playground (`569c528`), anthropics/claude-code (`90f2d5e`, mods directory), anthropics/claude-plugins-official (`e599fbc`), karanb192/awesome-claude-code-mods (`19d7d3ae`), whyashthakker/awesome-claude-code-mods (`c53a70b`), hamzafer/claude-code-mods (`22f830d`), matcra587/claude-themes (`8c3b74f`), awesome-opencode/awesome-opencode (`c125252`), kenryu42/claude-code-safety-net (`dca2a22`), backnotprop/plannotator (`8c3193a`), 777genius/agent-notifications (`8bd295d`), scasella/claude-flightdeck (`626cc0b`), data-goblin/claude-code-filetree (`ed9ef59`), ray-amjad/claude-code-mods (`d0e729f`), slkiser/opencode-quota (`7af4a67`), aihaipeng/opencode-dir-tree-tui (`883cff4`), fatihtoprakk/opencode-light-themes (`b6e2f18`), boxpositron/envsitter-guard (`f68281a`), rehydra-ai/rehydra-sdk (`19f0d53`), thedotmack/claude-mem (`09f100c`), openai/codex-plugin-cc (`db52e28`), and the MCP repositories in section 4
