# RPT-006 — Additional References

**Phase 6 of 8 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** the Documentation, OpenAI and Additional References sections of `research/research-sources.md` (skills.sh was covered in Phase 3), including shadcn/ui and Lucide, recorded for this phase on 2026-12-03.
**Out of scope:** models (T-121) and alternative platforms (T-124).

**Research date:** 2026-12-03

---

## 1. Method

- First use of the source intake flow: `scripts/intake_check.py --clone` (outside the repository) for every GitHub source, then reading of the relevant files. Hosted sources through their official pages.
- Community data not measured (T-126). Nothing was installed or tested (T-104).

## 2. Findings

| Source | License · last commit | What it is | Findings |
|--------|-----------------------|------------|----------|
| shadcn/ui (`shadcn-ui/ui`, `4057453`) | MIT · 2026-12-03 | Open-code React component system with a CLI | Ships an agent skill (`skills/shadcn`, installed with `npx skills add shadcn/ui`) that reads `components.json` and runs `shadcn info --json`, and an MCP server (`npx shadcn mcp`) set up with `shadcn mcp init --client claude, cursor, vscode, codex or opencode`. The OpenCode setup writes the OpenCode 1 form (`mcp.shadcn` in `opencode.json`); OpenCode 2 lists servers under `mcp.servers` (ADR-012) |
| Lucide (`lucide-icons/lucide`, `8e3f283`) | ISC · 2026-12-03 | Icon library with packages per framework | A project dependency, not an agent component; the default icon library of shadcn/ui |
| OpenAI Docs MCP (`https://developers.openai.com/mcp`) | Hosted by OpenAI | Public, read-only MCP server for OpenAI developer documentation | Documentation only; it does not call the OpenAI API and needs no key. Setup documented for Codex CLI, Claude Code, Cursor and VS Code |
| OpenAI Docs skill (`openai/skills` `skills/.curated/openai-docs`, `49f948f`) | Apache-2.0 (skill folder; no license at the repository root) | Skill that makes the agent use the Docs MCP first for OpenAI questions | Two scripts fetch official OpenAI documentation pages |
| OpenAI API documentation | — | API reference: Responses API, tools (MCP and connectors, shell, apply patch, code interpreter, file search), Agents SDK, prompt caching, compaction; Codex documentation (configuration, AGENTS.md, MCP, plugins, skills, subagents, hooks) | The API needs a paid key; its Codex pages are the source of PLT-003 |
| prompts.chat (`f/prompts.chat`, `86bf307`) | MIT code, CC0 prompts · 2026-12-03 | Open prompt library, self-hostable | Claude Code plugin with two skills (`prompt-lookup`, `skill-lookup`) and an MCP server, both backed by the hosted prompts.chat service |
| Awesome Claude (`awesomeclaude.ai`) | Website by Webfuse | Directory of Claude Code skills, MCP servers, guides and a cheatsheet | Discovery source; the site also promotes Webfuse's own product |
| Awesome Claude Code (`hesreallyhim/awesome-claude-code`, `79a228f`) | CC BY-NC-ND 4.0 · 2026-12-03 | Curated list of Claude Code resources | Discovery source; the license allows linking, not adapted copies |
| Post-mortems (`danluu/post-mortems`, `630562e`) | No license file · 2026-08-31 | List of public incident post-mortems | Reading material for reliability and incident response |
| Trending GitHub page (Notion) | — | Weekly list of fast-growing repositories | Not reachable from the research environment |

## 3. Notes for the Architecture Review

1. shadcn/ui is the only source that adds working components to the UI/UX and frontend domains (skill and MCP server); its OpenCode MCP entry must be written by hand in the OpenCode 2 form.
2. The OpenAI Docs MCP and skill help when working on Codex CLI or OpenAI APIs, without an API key.
3. The rest are references. `sources/references/` and `sources/prompts/` have no ID prefix yet (`docs/project/concepts.md`).

## 4. Gaps

- The Notion page of trending repositories could not be read; its content can be sent as text.

## 5. Sources Consulted

Repositories at the commits in section 2; `https://developers.openai.com/learn/docs-mcp`; `https://awesomeclaude.ai/llms.txt`.
