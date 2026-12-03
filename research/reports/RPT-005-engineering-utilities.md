# RPT-005 — Engineering Utilities, Methodologies, LSPs and Workflows

**Phase 5 of 8 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** engineering methodologies, utilities, language servers and workflows for the ten development domains of ADR-009, approved by the maintainer on 2026-12-03 in five parts: (1) methodologies, (2) utilities, (3) language servers per domain and their OpenCode 2 replacements, (4) workflow resources and the design of the automation flows of T-122 (ADR-014), (5) the utilities and methodologies layer of every domain.
**Delivery:** Iteration 1 covers parts 1 and 2; Iteration 2 covers parts 3 to 5.
**Out of scope:** models (T-121), alternative platforms (T-124), additional references (Phase 6).

**Research date:** 2026-12-03

---

# Iteration 1 — Methodologies and Utilities

## 1. Method

- Shallow clones of the roadmap sources and of ECC at the commits listed in section 6; license file, last commit, size, install route, scripts, network calls, commits made on the user's behalf, and support for the five target platforms, with OpenCode 2 checked separately (ADR-012).
- The resource files that Phase 5 must review: MET-001 to MET-003, UTL-001 to UTL-005 and the two workflow files. Five of them are conceptual patterns without a source section (T-114); their sources were looked for in Superpowers and ECC.
- Community data (authors, stars) was not measured (T-126). Nothing was installed or tested (T-104).

## 2. Methodologies

Superpowers is the primary engineering methodology (ADR-001). The three spec-driven frameworks of the roadmap were compared with it.

| Source | License · last commit | Install | Platforms | Findings |
|--------|-----------------------|---------|-----------|----------|
| Superpowers (`obra/superpowers`, `22f0b46`) | MIT · 2026-11-03 | Plugin or skills | Five platforms; OpenCode 2 from v6.4.1 (ADR-012) | Brainstorming writes a design spec (`docs/superpowers/specs/`), then a plan, test-driven execution and review. Specs are per task, not a living specification of the system |
| OpenSpec (`Fission-AI/OpenSpec`, `7413e41`) | MIT · 2026-12-03 | `npm` CLI, Node 22.20 or later | Skills and commands generated for OpenCode (`.opencode/skills`, `.opencode/commands`), Claude Code, Cursor, Gemini CLI; Codex through skills only | Light, brownfield-first: each change has a proposal, delta specs, design and tasks, and archiving merges the deltas into living specs (`openspec/specs/`). Plain Markdown. **Anonymous telemetry on by default**; off with `OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1` |
| Spec Kit (`github/spec-kit`, `9a5f602`) | MIT · 2026-12-03 | `uv tool install specify-cli`, Python 3.11 or later | 43 integrations, including the five platforms | Full process framework: constitution, specify, clarify, plan, tasks, implement; extensions, presets, workflows and catalogs. The OpenCode integration writes commands to `.opencode/commands/`, but its optional events plugin registers itself under the OpenCode 1 key `plugin` in `opencode.json`; the source says OpenCode 2 was not part of its checks |
| GSD Core (`open-gsd/gsd-core`, `863b597`) | MIT · 2026-12-03 | `npx @opengsd/gsd-core`, Node 24 or later | Claude Code, OpenCode 1 and 2, Codex, Cursor, Antigravity and others | Complete orchestration loop (discuss, plan, execute in parallel waves, verify, ship) that overlaps Superpowers end to end. Commits each task and its planning files by default (`commit_docs: true`); 113 MB, 4,589 files |

Conceptual patterns recorded in July 2026:

| File | Finding |
|------|---------|
| MET-001 Spec-Driven Development | Found in Superpowers (brainstorming and writing-plans produce a spec before code) and, as living specifications, in OpenSpec |
| MET-002 Provider-Agnostic Engineering | Found in Superpowers' porting guide (`docs/porting-to-a-new-harness.md`); the project applies it through ADR-005 |
| MET-003 Bootstrap Philosophy | Not found in Superpowers; the project's version is ADR-007 (setup from a clean machine, only tested steps automated) |
| UTL-003 Markdown Tools | Its repository is Spec Kit; the file describes Spec Kit under another name |

## 3. Utilities

| Source | License · last commit | What it is | Findings |
|--------|-----------------------|------------|----------|
| MarkItDown (`microsoft/markitdown`, `06dd724`) | MIT · 2026-12-02 | Converts PDF, Office, HTML, images, audio and more to Markdown for LLM input | Python 3.10 to 3.14; MCP server package `markitdown-mcp`; third-party plugins off by default; Azure and YouTube features are optional extras that call external services |
| Scrapling (`D4Vinci/Scrapling`, `03860ac`) | BSD-3-Clause · 2026-12-03 | Web scraping framework: HTTP fetchers, browsers, parsing, spiders | MCP server and agent skill; Markdown output. Also ships stealth browsers that get past Cloudflare challenges and proxy rotation, and its main sponsors sell proxies: those features can break site terms |
| AI Engineering Hub (`patchy631/ai-engineering-hub`, `042aeb5`) | MIT · 2026-10-30 | 93 tutorial projects on LLMs, RAG and agents | Learning material, not a tool to install |
| Claude Code Security Review (`anthropics/claude-code-security-review`, `0c6a49f`) | MIT · 2026-02-11 | GitHub Action that reviews pull requests for vulnerabilities | Needs a Claude API key as a repository secret; the source says it is not hardened against prompt injection and should review trusted pull requests only. Claude Code's built-in `/security-review`, PLG-017 Security Guidance and SKL-018 cover local review |
| ECC rules (`affaan-m/everything-claude-code` `rules/`, `4adeee6`) | MIT · 2026-11-19 | Markdown rules: a common layer (coding style, git workflow, testing, security, hooks, agents, performance) and 22 language folders | Source of UTL-005 Rules Engine. Claude Code reads them from `~/.claude/rules`; Cursor has its own rules folder in ECC; OpenCode through the `instructions` list; Codex and Gemini through AGENTS.md and GEMINI.md. ECC turns off the Claude co-author trailer by default |

## 4. Notes for the Architecture Review

1. Keep Superpowers as the primary methodology. Its per-task specs and a living-spec tool do not overlap if the living specs are used only where a project needs them.
2. OpenSpec is the lightest living-spec option that supports the five platforms with OpenCode 2 paths; telemetry must be turned off.
3. Spec Kit and GSD Core duplicate Superpowers' process; GSD's automatic commits conflict with the project's rule that nothing is committed without approval.
4. Record MarkItDown and, with limits, Scrapling for the data and AI engineering domains; keep the AI Engineering Hub and the security review action as references.
5. Give the conceptual patterns their sources (MET-001, MET-002, UTL-005) and close MET-003 and UTL-003 in favor of ADR-007 and a Spec Kit file.

## 5. Gaps

- Star counts and author counts not measured (T-126).
- Spec Kit's events plugin on OpenCode 2 and ECC's `instructions` route on OpenCode 2 are not documented by their sources.

## 6. Sources Consulted

| Repository | Commit |
|------------|--------|
| https://github.com/obra/superpowers | `22f0b46` |
| https://github.com/Fission-AI/OpenSpec | `7413e41` |
| https://github.com/github/spec-kit | `9a5f602` |
| https://github.com/open-gsd/gsd-core | `863b597` |
| https://github.com/microsoft/markitdown | `06dd724` |
| https://github.com/D4Vinci/Scrapling | `03860ac` |
| https://github.com/patchy631/ai-engineering-hub | `042aeb5` |
| https://github.com/anthropics/claude-code-security-review | `0c6a49f` |
| https://github.com/affaan-m/everything-claude-code | `4adeee6` |
