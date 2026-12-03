# Mods

## Resource Index

| ID | Resource | Summary |
|----|----------|---------|
| MOD-001 | [CC Safety Net](./MOD-001-cc-safety-net.md) | Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs. |
| MOD-002 | [Plannotator](./MOD-002-plannotator.md) | Local, browser-based review surface for plans and code from coding agents, with replies sent back to the agent. |
| MOD-003 | [Agent Notifications](./MOD-003-agent-notifications.md) | Desktop notifications for coding agents when they finish or need input, on macOS, Linux and Windows. |
| MOD-004 | [token-weather (Claude Code mod)](./MOD-004-token-weather.md) | Official sample mod that draws a forecast of the context window above the prompt. |
| MOD-005 | [blast-radius (Claude Code mod)](./MOD-005-blast-radius.md) | Official sample mod that holds a risky shell command, such as `rm -rf` or a force push, shows what it would change and asks to proceed or cancel. |
| MOD-006 | [replay-theater (Claude Code mod)](./MOD-006-replay-theater.md) | Official sample mod that adds a `/replay` command to step through the file edits Claude made in the last turn. |
| MOD-007 | [Flightdeck (Claude Code mod)](./MOD-007-flightdeck.md) | Live dashboard of context, cost, permission checks and subagents, without changing tool calls. |
| MOD-008 | [Filetree (Claude Code mod)](./MOD-008-claude-code-filetree.md) | File tree with Git status that highlights files as Claude reads or edits them; selecting a file passes its path to Claude. |
| MOD-009 | [Theme Examples (Claude Code desktop)](./MOD-009-theme-examples.md) | Official plugin with thirty-eight scenes to paint behind the Claude Code desktop window, light and dark. |
| MOD-010 | [OpenCode Quota](./MOD-010-opencode-quota.md) | Quota toasts and token tracking for OpenCode sessions. |
| MOD-011 | [OpenCode Dir Tree TUI](./MOD-011-opencode-dir-tree-tui.md) | File tree sidebar for the OpenCode terminal with Git changes and quick file actions. |
| MOD-012 | [OpenCode Light Themes](./MOD-012-opencode-light-themes.md) | Curated collection of 21 light color themes for OpenCode. |
| MOD-013 | [secret-guard (Claude Code mod)](./MOD-013-secret-guard.md) | Keeps API keys and tokens out of Claude's context, files and commits: hides them in tool output and asks before writing or committing one. |
| MOD-014 | [Recording Mode (Claude Code mod)](./MOD-014-recording-mode.md) | Masks keys, personal details and business figures on screen and keeps private files closed while recording. |
| MOD-015 | [Collision Guard (Claude Code mod)](./MOD-015-collision-guard.md) | Asks before Claude edits a file that another open chat changed in the last 30 minutes, and offers to move the work to a git worktree. |
| MOD-016 | [Goal Meter (Claude Code mod)](./MOD-016-goal-meter.md) | Progress bar and ETA for `/goal`, built from Claude's own task plan, with every chat's goal in one pane. |
| MOD-017 | [mission-control (Claude Code mod)](./MOD-017-mission-control.md) | `/mission` opens a live map of the main agent, its subagents and every tool call, plus a code map of the files they touch. |
| MOD-018 | [usage-meter (Claude Code mod)](./MOD-018-usage-meter.md) | Small bars above the prompt with the plan's 5-hour and 7-day usage, the reset countdown and the session's cost. |
| MOD-019 | [md-preview (Claude Code mod)](./MOD-019-md-preview.md) | Shows the Markdown files Claude edits, rendered like GitHub, in a pane next to the chat, before and after side by side. |
| MOD-020 | [Ponytail](./MOD-020-ponytail.md) | Minimalism ruleset injected every turn so coding agents justify each line before writing it, with lite, full and ultra levels. |
| MOD-021 | [Cache Keeper (Claude Code mod)](./MOD-021-cache-keeper.md) | Shows whether a chat's prompt cache is warm, what a cold restart would cost, keeps big chats warm and hands a chat off to a fresh one. |
| MOD-022 | [context-bar (Claude Code mod)](./MOD-022-context-bar.md) | The context window as a stacked bar above the prompt, one color per category, with token counts and the compaction point. |
| MOD-023 | [rulebook-guard (Claude Code mod)](./MOD-023-rulebook-guard.md) | Writing and git rules: replaces em dashes in prose and asks before `git commit --amend`, an unformatted push or personal details. |
| MOD-024 | [next-steps (Claude Code mod)](./MOD-024-next-steps.md) | After each turn, two or three likely next prompts above the prompt, drafted with a single key. |
| MOD-025 | [where-am-i (Claude Code mod)](./MOD-025-where-am-i.md) | A live recap above the prompt: goal, doing now, waiting on you, next; `/where` for a longer one. |
| MOD-026 | [session-saver (Claude Code mod)](./MOD-026-session-saver.md) | Names untitled sessions and `/park` saves where you left off, shown again when the session is resumed. |
| MOD-027 | [agent-radar (Claude Code mod)](./MOD-027-agent-radar.md) | One live line above the prompt per running subagent or background shell: model, time, tool count and current action. |
| MOD-028 | [heatmap (Claude Code mod)](./MOD-028-heatmap.md) | A GitHub-style grid of Claude Code time in a `/heatmap` pane, with streaks, peaks and top projects. |
| MOD-029 | [cache-clock (Claude Code mod)](./MOD-029-cache-clock.md) | A prompt-cache line under the status line from Claude Code's own figures: time left while warm, hit rate and misses. |

---

Generated automatically by `scripts/update_indexes.sh`.
