# RPT-008 — Alternative Platforms

**Phase 7, Iteration 2 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** the open-source coding agents, agentic development environments and general agents of `research/research-sources.md` (T-124), evaluated as alternatives to the five target platforms of ADR-005 and as the basis of the setup guides (T-123).

**Research date:** 2026-12-03

---

## 1. Method

Shallow clones with `scripts/intake_check.py --clone` (outside the repository) of the 19 repositories; reading of each README for license, activity, Linux support, MCP, Agent Skills, AGENTS.md, subagents, local models, Agent Client Protocol (ACP) and telemetry. Nothing was installed or tested (T-104). Community data not measured (T-126).

## 2. Coding agents

| Agent | License · last commit | Findings |
|-------|-----------------------|----------|
| Qwen Code (`QwenLM/qwen-code`, `51b6fe3d`) | Apache-2.0 · 2026-12-04 | Terminal agent; OpenAI, Anthropic, Gemini and Qwen APIs, any third-party provider or local model (Ollama, vLLM); skills, subagents, MCP, AGENTS.md, ACP. Its daemon listens on loopback without authentication by default |
| goose (`block/goose`, `52b3d71`) | Apache-2.0 · 2026-12-03 | Desktop app and CLI; MCP; ACP; local models through Ollama; part of the Agentic AI Foundation (Linux Foundation) |
| Mistral Vibe (`mistralai/mistral-vibe`, `0634fdb`) | Apache-2.0 · 2026-12-03 | Terminal agent built for Devstral (MDL-003); telemetry and crash reports on until `enable_telemetry = false` |
| Pi (`badlogic/pi-mono`, `4d05188`) | MIT · 2026-12-03 | Minimal harness with extensions, skills and prompt templates; no built-in subagents or plan mode by design |
| OpenHands (`All-Hands-AI/OpenHands`, `2c4f474`) | MIT · 2026-12-03 | Coding agent plus Agent Canvas, which runs OpenHands, Claude Code, Codex, Gemini CLI, Pi, OpenCode or any ACP agent on local, remote or cloud backends |
| Kilo Code (`Kilo-Org/kilocode`, `9d2c774`) | MIT · 2026-12-03 | Editor agent; its CLI is a fork of OpenCode |
| Cline (`cline/cline`, `fa6a345`) | Apache-2.0 · 2026-12-01 | Editor agent (VS Code family); MCP; skills; Ollama |
| DeepSeek Harness (`deepseek-ai/deepseek-harness`, `841f76d3`) | MIT · 2026-11-28 | Developer preview; the README warns of compatibility-breaking changes |
| Kimi CLI (`MoonshotAI/kimi-cli`, `9ab1286`) | Apache-2.0 · 2026-09-22 | Terminal agent; MCP; ACP; no commits since September |
| Aider (`Aider-AI/aider`, `5dc9490`) | Apache-2.0 · 2026-05-22 | Terminal pair programming; no commits since May |
| Roo Code (`RooCodeInc/Roo-Code`, `b867ec9`) | Apache-2.0 · 2026-05-15 | Editor agent; no commits since May |

## 3. Agentic development environments

| Environment | License · last commit | Findings |
|-------------|-----------------------|----------|
| Emdash Classic (`generalaction/emdash`, `721142f`) | Apache-2.0 · 2026-12-03 | Desktop app (Linux x64 build) that runs Claude Code, Codex, Cursor, OpenCode, Qwen Code and other agents in parallel git worktrees, locally or over SSH; detects installed agent CLIs; optional telemetry, off with `TELEMETRY_ENABLED=false`. "Classic" is the open-source app; the team product (Emdash) is separate |
| Orca (`stablyai/orca`, `11c8c894`) | MIT · 2026-12-03 | Desktop app for macOS, Windows and Linux; parallel agents in worktrees with the user's subscriptions; bots in Slack, Linear or GitHub; anonymous usage data with an opt-out; about 40,000 files |
| Mux (`coder/mux`, `737c72b`) | AGPL-3.0 · 2026-12-03 | Agent multiplexer with isolated workspaces (local, worktree or SSH) |
| Claude Squad (`smtg-ai/claude-squad`, `070eb93`) | AGPL-3.0 · 2026-11-13 | Small terminal manager (tmux and worktrees) for several agents |
| opcode (`winfunc/opcode`, `c24004d`) | AGPL-3.0 · 2026-11-06 | Desktop interface for Claude Code only; usage analytics dashboard of its own |
| Open Design (`nexu-io/open-design`, `de4359c`) | Apache-2.0 · 2026-12-03 | Local design workspace that drives existing agents (OpenCode, Claude Code, Codex); bring your own key; on Linux it runs from source only |

## 4. General agents

| Agent | License · last commit | Findings |
|-------|-----------------------|----------|
| OpenClaw (`openclaw/openclaw`, `bb92a421e`) | MIT · 2026-12-04 | Personal assistant in messaging channels; its daily update check is on by default and derives approximate location from the request |
| Hermes Agent (`NousResearch/hermes-agent`, `94485992`) | MIT · 2026-12-04 | Terminal interface, messaging gateway, scheduled automations and subagents; any model provider |

## 5. Notes for the Architecture Review

1. Making any agent a sixth target platform would add a compatibility column to every adopted resource (ADR-005) and to the tests of Phase 8.
2. Qwen Code is the most complete free alternative: any provider and local models (ADR-006), skills, subagents, MCP and AGENTS.md.
3. One environment for the setup guides (T-123): Emdash Classic and Orca cover the five platforms on Linux; Claude Squad is the lightest option for a light laptop.
4. Aider, Roo Code and Kimi CLI show reduced activity.

## 6. Sources Consulted

Repositories at the commits listed above.
