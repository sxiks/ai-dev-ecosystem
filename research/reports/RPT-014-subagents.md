# RPT-014 — Subagents

**Phase 8, first step · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** maintainer request of 2026-12-07: complete the collection of subagents, documented and ready to implement, consistent with the project, compatible with the five platforms and scalable; a wider range than first proposed. Placed at the start of Phase 8 and done before setup begins (maintainer decision of 2026-12-07).
**Research date:** 2026-12-07
**Status:** accepted on 2026-12-07 (review: `docs/reviews/RPT-014-architecture-review.md`). Selection approved; model assignment decided (ADR-020); Cursor renamed Grok Build (ADR-021). Nothing was installed, run or tested; compatibility stays documented, not tested.

---

## 1. Method

- Platforms: official documentation consulted on 2026-12-07 (links in §9). Where an official page was not reachable, the item says so.
- Sources: shallow clones at the commits listed in §4, license read file by file; candidates compared role by role on their full text (ADR-008 rule).
- Gaps checked against the 40 agents, the Superpowers workflow (ECO-002) and the usage model (RPT-013).

## 2. What Was Missing

| Gap | Evidence |
|-----|----------|
| Empty subagent layer | `sources/subagents/` had no resource; ADR-016 left it without a prefix |
| Workflow subagents without files | Superpowers implementer and reviewers only mentioned inside ECO-002 and ADR-008 |
| Invocation not recorded | The 40 agents did not say whether they run as main agents or delegated helpers |
| Delegation per platform not recorded | PLT-001 to PLT-005 listed locations only |
| Codex conversion misdescribed | Seven agent files said "Markdown agent adapted"; Codex needs TOML (corrected) |

## 3. Platforms

| | Claude Code | OpenCode 2 | Codex CLI | Gemini CLI | Grok Build (formerly Cursor) |
|---|---|---|---|---|---|
| Format | Markdown + YAML | Markdown + YAML | TOML | Markdown + YAML | Markdown + YAML |
| Project folder | `.claude/agents/` | `.opencode/agents/` | `.codex/agents/` | `.gemini/agents/` | `.cursor/agents/`, also `.claude/agents/` and `.grok/agents/` |
| Required fields | `name`, `description` | `description` | `name`, `description`, `developer_instructions` | `name`, `description` | `name`, `description` |
| Automatic delegation | Yes, from `description` | Model chooses from `description` | No: only when asked or instructed | Yes | Yes |
| Explicit call | `@agent-<name>`, by name, `--agent` | By name through the `subagent` tool | Ask in the prompt; `/agent` switches threads | `@name` | By name |
| Built-in subagents | Explore, Plan, general-purpose, `claude`, `statusline-setup`, `claude-code-guide`, `web-fetch` | `general`, `explore` | `default`, `worker`, `explorer` | `codebase_investigator`, `cli_help`, `generalist`, `browser_agent` | Explore and others (list not quoted) |
| Nesting | Up to 3 levels | `general` cannot launch more | `max_depth` 1 by default | Not allowed | Not documented |
| Parallel | At least 20 at once | Background child sessions | `max_threads` 6 by default | Parallel per Google's announcement | Several at once (third-party summary) |
| Model per subagent | `model` | `model` | `model`, `model_reasoning_effort` | `model` | `model` |
| Read-only | `tools` / `disallowedTools` | `permissions` | `sandbox_mode` | `tools` | `readonly` |

Notes:

- Claude Code plugin subagents ignore `hooks`, `mcpServers` and `permissionMode`; copying the file to `.claude/agents/` keeps them.
- Gemini CLI now documents `model` per subagent and confirms `~/.gemini/agents/`; RPT-012 §3.3 recorded per-subagent models as unsupported (corrected by ADR-020).
- Cursor became Grok Build on 2026-11-30; the cursor.com subagents page redirects to docs.grok.com. Forum reports (not official) describe the `model` field being ignored in some cases and `readonly` not applied to plugin subagents.
- Mistral Vibe, Letta Code and Augment also document subagents; they are not target platforms.

## 4. Sources

| Source | Commit | License | Content | Use |
|--------|--------|---------|---------|-----|
| obra/superpowers | `22f0b46` | MIT | Implementer, task reviewer, re-review, code reviewer and builder-check prompts | Recorded (SAG-001 to SAG-005) |
| anthropics/claude-plugins-official | `47b2221` | Apache-2.0 per plugin | feature-dev, pr-review-toolkit, code-simplifier, code-modernization, plugin-dev agents | Main source of specialized reviewers |
| affaan-m/everything-claude-code | `4adeee6` | MIT | 70+ agents; shorter rewrites of the Anthropic reviewers; commit-reviewer, docs-lookup, build-error-resolver, framework reviewers | Selected roles |
| wshobson/agents | `e66c24f` | MIT | 150+ agents in plugins | Selected roles |
| VoltAgent/awesome-claude-code-subagents | `ed74d11` | MIT | 166 agents, mostly from one 285-line template; 15 reference `context-manager` | docs-drift-editor only |
| 0xfurai/claude-code-subagents | `6b76c35` | MIT | 140 technology experts from one template | Reference |
| davepoon/claude-code-subagents-collection | `c88ef34` | MIT | Aggregated collection | Reference |
| lst97/claude-code-sub-agents | `96f5a50` | MIT | 37 agents; overlaps wshobson | Reference |
| iannuttall/claude-agents | `f7df2c3` | MIT | 7 agents | Reference |
| vijaythecoder/awesome-claude-agents | `2050f3c` | MIT | Agent team with orchestrators | Reference |
| proflead/codex-agents-library | `ab1fbbb` | MIT | Codex TOML agents | Reference for the Codex adapter |
| github/awesome-copilot | `8d5f0a6` | MIT | VS Code Copilot agents | Reference (not a target platform) |
| contains-studio/agents | `a5a480c` | None found | 40+ agents | Rejected: no license |
| anthropics/claude-code | `cf4609e` | Anthropic commercial terms | Plugins also published in claude-plugins-official | Reference; the Apache copies are used |
| `claude-security` plugin (claude-plugins-official) | `47b2221` | Own license, not OSI | Security scan agents | Rejected |

## 5. Comparison by Role

| Role | Candidates compared | Chosen | Why |
|------|---------------------|--------|-----|
| Codebase exploration | Anthropic code-explorer; ECC code-explorer | Anthropic (SAG-006) | Original; read-only tool list; ECC copy kept as alternative |
| Feature blueprint | Anthropic code-architect; wshobson architect-review | Anthropic (SAG-007) | Starts from the existing code |
| Legacy discovery | Anthropic legacy-analyst; vijaythecoder code-archaeologist | Anthropic (SAG-008) | Read-only, licensed per plugin |
| Library documentation | ECC docs-lookup | SAG-009 | Uses Context7, already adopted (MCP-006) |
| Web research | wshobson search-specialist; VoltAgent search-specialist and research-analyst | wshobson (SAG-010) | Hand-written; VoltAgent uses the generic template |
| Log analysis | wshobson error-detective; VoltAgent error-detective | wshobson (SAG-011) | Short, focused |
| Silent failures, type design, test coverage, comments | Anthropic pr-review-toolkit; ECC rewrites | Anthropic (SAG-012 to SAG-015) | Originals, fuller prompts |
| Simplification | Anthropic code-simplifier (two copies); iannuttall code-refactorer; VoltAgent refactoring-specialist | Anthropic code-simplifier plugin (SAG-016) | Standalone, behavior-preserving |
| Architecture critique | Anthropic architecture-critic; wshobson architect-review; VoltAgent architect-reviewer | Anthropic (SAG-017) | Adversarial; looks for simpler options |
| Threat modeling | wshobson threat-modeling-expert | SAG-018 | Design level, complements AGT-014 and AGT-036 |
| Performance | wshobson performance-engineer; ECC performance-optimizer; VoltAgent | wshobson backend version (SAG-019) | Backend focus; ECC is JavaScript-oriented |
| Visual validation | wshobson ui-visual-validator | SAG-020 | Screenshot-based check |
| Test suites | wshobson test-automator (several copies); Anthropic test-engineer; VoltAgent | wshobson unit-testing (SAG-021) | General; Anthropic's targets modernization |
| Build errors | ECC build-error-resolver | SAG-022, selective | npm commands adapted to the Python tools |
| Documentation drift | VoltAgent docs-drift-editor | SAG-023 | Minimal edits, never invents commands or URLs |
| Commit messages | ECC commit-reviewer | SAG-024 | Never commits; the commit-msg hook stays the gate |
| Agent and skill engineering | Anthropic agent-creator, skill-reviewer; wshobson eval-judge, prompt-engineer; ECC agent-evaluator | SAG-025 to SAG-028 | Grow the layer by rule (ADR-019) |
| Framework reviewers | ECC fastapi-reviewer, django-reviewer | AGT-041, AGT-042 | Backend domain; Python tools |
| Shell scripts | wshobson bash-pro, posix-shell-pro | AGT-043 bash-pro | Repository scripts (T-132) |

Not chosen for a role-bound dependency: wshobson ship-mate `playwright` (routes failures back to its own developer agent), Anthropic champion-kit `repo-scout` (evidence gatherer for its own skills). Not chosen as a pattern: orchestrators (`context-manager`, `multi-agent-coordinator`, `tech-lead-orchestrator`, `agent-organizer`), because Superpowers coordinates delegation (ADR-001). VoltAgent `ai-writing-auditor` overlaps the adopted unslop skills.

## 6. Design

- Agent or subagent, the single source format and the adapter mapping: ADR-019.
- Model per agent and subagent: ADR-020. The Superpowers templates require a model per subagent by task difficulty; under ADR-020 their tiers decide it.
- Grok Build name: ADR-021.

## 7. Open Items

| Item | Task |
|------|------|
| Render subagent and agent files per platform, with the read-only mapping and the model tables; adapt SAG-022 commands | T-135 |
| Choose free and open-source models for each tier and role | T-136 |
| Test delegation on each platform (lists, runs a small task, returns) | T-104 |

## 8. Effect on Counts

280 resources before; 311 after: 28 subagents (27 adopted, 1 selective) and 3 agents (adopted).

## 9. Sources Consulted

- Claude Code: https://code.claude.com/docs/en/sub-agents.md
- OpenCode: https://opencode.ai/docs/agents/
- Codex CLI: https://developers.openai.com/codex/subagents · https://developers.openai.com/codex/concepts/subagents.md · https://developers.openai.com/codex/multi-agent
- Gemini CLI: https://geminicli.com/docs/core/subagents.md · https://developers.googleblog.com/subagents-have-arrived-in-gemini-cli/
- Grok Build (formerly Cursor): https://cursor.com/docs/subagents · https://cursor.com/docs/context/subagents · https://forum.cursor.com/t/subagent-model-choice-not-respected/163645 · https://forum.cursor.com/t/readonly-true-is-not-applied-to-plugin-shipped-subagents-works-in-cursor-agents/173787
- Rename: https://thenewstack.io/spacex-cursor-grok-build/
- Repositories: the commits of §4 on GitHub.
