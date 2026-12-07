# RPT-010 — New Sources (Pre-Consolidation Intake)

**Phase 7, Iteration 4 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** the sources the maintainer supplied on 2026-12-06 before approving RPT-999 — `recursos_organizados.md`, `fuentes_reels_info2.md` and four PDF guides (Nemotron 3 Ultra with OpenCode, Agentic OS, Claude Code advisor mode, CLI-Anything) — plus the alternatives found while checking them.
**Research date:** 2026-12-06
**Status:** accepted on 2026-12-06 (review: `docs/reviews/RPT-010-architecture-review.md`). Section 0 records the maintainer's decisions; resource files written with `scripts/new_resource.py`.

## 0. Maintainer Decisions of 2026-12-06

| # | Decision | Effect in this report |
|---|----------|-----------------------|
| 1 | unslop-anything **adopted** for web and mobile projects (local scanner; its research scripts are never run automatically because they call the network); unslop **adopted** for web projects as a UI review complement, with the attribution its CC BY 4.0 license requires when redistributed; Understand Anything **adopted** as part of the base of every profile, on demand, avoiding unnecessary full scans, `.ua/` kept out of Git unless there is a reason to version it | §3.1–3.4 |
| 1b | The other RPT-010 proposals stay as proposed: Engram, break-ui and mobile-native adopted; animate-expo, skills CLI and Nemotron 3 Ultra selective; the other references unchanged | §3.1 |
| 2 | SKL-001 stays adopted: an explicit license declaration in the README or a manifest is valid evidence without a LICENSE file; with no declaration no license is assumed | §2; criterion added to ADR-010 |
| 3 | Strix **rejected**; ZAP **adopted** (main DAST tool); Nuclei **selective** (complementary scans); Darkmoon **reference** | §3.5 |
| 7 | Dependency vulnerability scanning: OSV-Scanner adopted, pip-audit selective, `npm audit` as a check (confirmed by the maintainer on 2026-12-06) | §3.7 |

Decisions 4 to 6 (models, Obsidian, repositories) are recorded in RPT-012.

---

## 1. Method

- GitHub sources: shallow clones with `scripts/intake_check.py --clone` (license, last commit, files, network lines, packaging), then reading of the skills, plugin manifests and install scripts.
- Products and services: official documentation found through web search; pages that the search could not find are marked **not reachable** (the session cannot open addresses that a search did not return).
- PDFs: read in full; their claims are checked against official documentation where possible.
- Nothing was installed, run or tested (T-104). Compatibility values below follow ADR-005 and are all **documented, not tested**.

Decision vocabulary (ADR-004): candidate, adopted, selective, reference, rejected, superseded. **Not recorded** means the source is listed in `research/research-sources.md` as reviewed but gets no resource file (out of scope, unreachable or not a component).

## 2. Sources Already in the Catalog

| Source | Catalog entry | New facts (2026-12-06) | Proposal |
|--------|---------------|------------------------|----------|
| multica-ai/andrej-karpathy-skills | SKL-001 (adopted) | Last commit `2c60614` (2026-04-20). **No LICENSE file**; MIT is declared in the README and in `plugin.json` | Keep adopted (**decided 2026-12-06**). Record both declarations and the missing LICENSE file in SKL-001. Rule added to ADR-010: an explicit declaration in the README or a manifest is valid evidence; no declaration, no license assumed. Consistent with SKL-063 (no declaration at all, reference) |
| DietrichGebert/ponytail | MOD-020 (selective) | No change | No change |
| thedotmack/claude-mem | PLG-002 (reference) | Overlaps Engram (section 4) | No change |
| emilkowalski/skills | SKL-043 to SKL-046 (adopted) | MIT, `f2a50de` (2026-12-02). The repository now holds 21 skills; four are catalogued | Add three (section 3.2); the rest stay unrecorded |
| Panniantong/Agent-Reach | PLG-023 (reference) | No change | No change |
| tashfeenahmed/freellmapi | UTL-007 (reference) | No change; still the only gateway that lets Claude Code use free tiers | No change |
| NVIDIA/SkillSpector | UTL-006 (adopted) | No change | No change |
| HKUDS/CLI-Anything (PDF guide) | PLG-021 (adopted) | The guide matches PLG-021; it also names CLI-Hub (`pip install cli-anything-hub`) | Note CLI-Hub in PLG-021 |
| vercel-labs/skills (`find-skills`) | `research-sources.md` (candidate install route for T-125) | MIT, `188e876`. CLI that installs skills into OpenCode, Claude Code, Codex, Cursor and 75 more agents; anonymous telemetry, off with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` | New utility, section 3.4 |
| Engram (`Gentleman-Programming/engram`) | **Installed on the workstation (`docs/setup/workstation.md`, ADR-012) but without a resource file** | MIT, `11521f4` (2026-11-24). Go binary, SQLite FTS5, MCP (27 tools), HTTP API, TUI, Git Sync between machines, optional cloud; `engram setup` for Claude Code, OpenCode, Codex, Gemini CLI and Cursor; Obsidian export in beta | **Inconsistency:** an installed component with no resource file. New MCP entry, section 3.3 |

## 3. Proposed New Resources

### 3.1 Decision summary

| Proposed ID | Resource | Layer · domain | Proposal |
|-------------|----------|----------------|----------|
| SKL-064 | unslop-anything | Skills · UI/UX design, Mobile | **Adopted (decided)** |
| SKL-065 | break-ui (Emil Kowalski) | Skills · Frontend | Adopted |
| SKL-066 | mobile-native (Emil Kowalski) | Skills · Mobile, Frontend | Adopted |
| SKL-067 | animate-expo (Emil Kowalski) | Skills · Mobile | Selective |
| SKL-068 | Understand Anything | Skills · Cross-cutting | **Adopted (decided)**, base of every profile, on demand |
| MCP-028 | Engram | MCP servers · Cross-cutting (memory) | Adopted |
| UTL-030 | skills CLI (vercel-labs/skills) | Utilities · Cross-cutting | Selective |
| MDL-008 | Nemotron 3 Ultra (NVIDIA API trial) | Models · hosted free tier | Selective |
| SKL-069 | unslop (heydamir) | Skills · UI/UX design | **Adopted (decided)**, web projects |
| PLG-025 | Floorplan | Plugins · Cross-cutting | Reference |
| UTL-031 | ZAP | Utilities · Cybersecurity (DAST) | **Adopted (decided)** |
| UTL-032 | Nuclei | Utilities · Cybersecurity | **Selective (decided)** |
| UTL-033 | Darkmoon | Utilities · Cybersecurity | **Reference (decided)** |
| UTL-034 | OSV-Scanner | Utilities · Cybersecurity (SCA) | **Adopted (confirmed 2026-12-06)** |
| UTL-035 | pip-audit | Utilities · Cybersecurity (SCA) | **Selective (confirmed 2026-12-06)** |
| — | Strix | Utilities · Cybersecurity | **Rejected (decided)**; no resource file, recorded in `research-sources.md` |
| MCP-029 | Basic Memory | MCP servers · memory | Reference |
| SKL-070 | Obsidian Skills (kepano) | Skills · knowledge management | Reference (Obsidian postponed, decision 5, RPT-012) |
| PLG-026 | Oh My OpenAgent | Plugins · OpenCode | Reference |
| REF-008 | Harness² | References | Reference |
| REF-009 | ECC `agentic-os` skill (Agentic OS guide) | References | Reference |
| SKL-071 | Logo Design Skill | Skills · UI/UX design | Reference |

IDs are the next free numbers at `8363d7d` (UTL-031 now goes to ZAP, since Strix gets no file); they are assigned by `scripts/new_resource.py` only after approval. A selection file for `scripts/new_resource.py` is delivered with this draft, outside the repository; it passes `--dry-run` and is run only after approval.

### 3.2 Design and frontend skills

| Resource | Facts | What it adds · problem solved | Pros | Cons · risks | Overlap | Compatibility (documented, not tested) | Proposal |
|----------|-------|-------------------------------|------|--------------|---------|------------------------------------------|----------|
| unslop-anything (`erkamyaman`) | MIT · `88363dd` (2026-12-06) · `plugin.json` for Claude Code, Codex, Cursor, OpenCode, Gemini, Copilot · `detect.js` scanner has no network calls; the `research/` scripts fetch pages | Review and treatment of AI-looking UI **in mobile apps** (SwiftUI, UIKit, Compose, React Native, Expo, Flutter) and web; deterministic scan | The Mobile domain has the thinnest skill layer (2 skills); offline scanner | Large skill; research scripts reach the network (do not run them) | SKL-047 anti-ui-slop (finish gate, web), SKL-038 baseline-ui, SKL-041 improve-ui | Fully Compatible on the five targets (`SKILL.md` plus manifests) | **Adopted (decided):** web and mobile projects; use the local `detect.js` scan; never run the `research/` scripts automatically (network). Order on web: SKL-069 unslop and SKL-064 during review, SKL-047 as the finish gate |
| break-ui | MIT · same repository | Feeds worst-case data (long names, empty lists, non-Latin text, extreme numbers) into a component and renders it | Fills a testing gap: no adopted skill tests UI against edge data | None found | SKL-017 webapp-testing (browser tests, not data cases) | Fully Compatible (plain `SKILL.md`) | **Adopted** |
| mobile-native | MIT · same repository | CSS and meta fixes that make a web app feel native on phones (100vh, tap highlight, input zoom, sticky hover) | Small, concrete; Mobile and Frontend | Web-only (not native apps) | None | Fully Compatible | **Adopted** |
| animate-expo | MIT · same repository | Animation decisions for React Native and Expo | Mobile domain; same author as SKL-043 | Only useful in React Native projects | SKL-043 animate (web) | Fully Compatible | **Selective:** React Native and Expo projects |
| unslop (`heydamir`) | CC BY 4.0 · `8091f22` (2026-12-05) · Claude Code plugin, Codex, Antigravity | Same purpose as unslop-anything, web only | Clear ordered method | CC BY 4.0 asks for attribution when redistributing; overlaps three adopted skills | SKL-047, SKL-038, SKL-064 | Fully Compatible (skill), Platform-Specific packaging | **Adopted (decided):** web projects, UI review complement; the CC BY 4.0 attribution (author, license, link, changes) is kept in any copy the project redistributes |
| Logo Design Skill | MIT · `e9eaddc` · 1,565 files | SVG logo concepts checked against a logo set | Complete brand kit | Brand design is outside the ten domains' daily work; very large | None | Fully Compatible (skill) | **Reference** |
| Other Emil Kowalski skills (17) | MIT | `apple-design`, `gestures`, `choreograph`, `pick-ui-library` and others | — | Overlap SKL-043 to SKL-046 or are personal-taste guides | — | — | **Not recorded** |

### 3.3 Memory and knowledge management

| Resource | Facts | What it adds | Pros | Cons · risks | Overlap | Compatibility | Proposal |
|----------|-------|--------------|------|--------------|---------|---------------|----------|
| Engram | See section 2 | Persistent, project-aware memory shared by all five platforms; Git Sync between the test machines | Already installed; one binary; local by default; the only memory component whose documentation covers the five targets | Memory can store secrets if the agent saves them; cloud mode sends data out (keep it off); beta Obsidian export | PLG-002 claude-mem (Claude Code only), MCP-002 Memory State (reference), MCP-010 GBrain (reference), Basic Memory | `engram setup` documented for OpenCode (plugin, Native), Claude Code, Codex, Gemini CLI and Cursor: Fully Compatible | **Adopted**, local mode only, cloud off; confirm the installed version on the test machines (T-89) |
| Basic Memory | AGPL-3.0 · `bcb567a` · Python 3.12+ · MCP server, Markdown files plus SQLite index, Obsidian-compatible | Memory as readable Markdown notes | Human-readable store | AGPL; second memory system next to Engram | Engram | Adaptable (MCP) on the five targets | **Reference** |
| Obsidian Skills (`kepano/obsidian-skills`) | MIT · `9c9560a` · Agent Skills format: Obsidian Markdown, Bases, JSON Canvas, `obsidian-cli` (needs Obsidian running) | Lets an agent write valid Obsidian notes (wikilinks, properties) | Official author (Obsidian's CEO); works on any skills platform | Only useful if Obsidian is adopted | — | Fully Compatible (skills) | **Reference**; Obsidian postponed on 2026-12-06 (RPT-012 §4) |
| Obsidian MCP servers (`mcp-obsidian`, `obsidian-mcp-server` and others) | Need Obsidian running with the Local REST API community plugin and an API key | Agent access to a vault through Obsidian | — | Extra plugin, a key and a running app for what file access already does | MCP-012 Filesystem, platform file tools | Adaptable | **Not recorded** |
| HeyBrain | Commercial hosted "company brain" with MCP and Drive/Notion connectors | Shared team memory | — | Hosted service, data leaves the machine; team product | Engram | — | **Not recorded** (privacy rule, out of scope) |
| Obsidian (application) | Free for all uses, including commercial, since 2025-02-20; local Markdown; proprietary code | Note interface on top of Markdown | — | — | — | — | **Postponed** (decision 5, RPT-012 §4); not a component |

### 3.4 Code understanding, orchestration and installation

| Resource | Facts | What it adds | Pros | Cons · risks | Overlap | Compatibility | Proposal |
|----------|-------|--------------|------|--------------|---------|---------------|----------|
| Understand Anything (`Egonex-AI/Understand-Anything`) | MIT · `b232f35` (2026-11-25) · 538 files, 290 scripts, 9 skills (`/understand`, `-chat`, `-diff`, `-explain`, `-onboard`, `-domain`, `-knowledge`, `-dashboard`, `-figma`) · install script for Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode and others | Knowledge graph of a codebase (files, functions, dependencies) with plain-language summaries, onboarding guide and diff impact | Fills the "understand an existing or AI-generated codebase" and "resume after days" needs; cross-platform; graph stored in the project (`.ua/`) | Multi-agent pipeline: many tokens per full scan; a dashboard (React) to build; Figma part calls an external API | Floorplan; AGT-030 Mermaid Expert (diagrams only) | Native on Claude Code (plugin), Fully Compatible on the other four through its installer | **Adopted (decided):** part of the `base` profile, invoked on demand; prefer `/understand-diff` and `/understand-explain` on one area over a full `/understand`; a full scan only for a new or unfamiliar codebase; SkillSpector scan before installing; `.ua/` in `.gitignore` until there is a stated reason to version it |
| Floorplan (`haydenschmitty/floorplan`) | MIT · `94f81b4` · Claude Code and Codex plugins only · zero dependencies | Interactive map of a codebase with health checks | Simple | Two platforms; same function as Understand Anything | Understand Anything | Platform-Specific (Claude Code, Codex); Unsupported elsewhere | **Reference** |
| skills CLI (`vercel-labs/skills`) | See section 2 | One command installs a skill into several agents' folders | Solves the shared-installation step of Phase 8 (T-125) and is the install route named by the Agentic OS guide | Telemetry on by default; installs from any repository (scan first) | ECC and Superpowers installers | Fully Compatible (writes each platform's skill folder) | **Selective:** with `DISABLE_TELEMETRY=1`, only after a SkillSpector scan |
| Oh My OpenAgent (`code-yeongyu/oh-my-openagent`, npm `oh-my-opencode`) | `589dfcd9` (2026-12-07) · 16,982 files · **Sustainable Use License 1.0** (source-available, not an open-source license; a mirror lists it as MIT, the repository's `LICENSE.md` says SUL-1.0) · multi-model agent orchestration for OpenCode, refactor toward Codex and others in progress | Routes tasks to different models with background agents | Shows the "specialized models" option of RPT-012 working on OpenCode | Not open source; very large; overlaps OpenCode 2's own agents, per-agent models and permissions | OpenCode 2 built-in agents (ADR-012) | Platform-Specific (OpenCode) | **Reference** |
| Omega Agent Orchestration (murphmaxxing) | Page **not reachable**; the list describes Opus planning and Haiku executing | — | — | — | Claude Code's own `opusplan`, advisor tool and `CLAUDE_CODE_SUBAGENT_MODEL` | — | **Not recorded**; the pattern is covered by official features (section 3.6) |
| Harness² (`google-research/harness2`) | Apache-2.0 · `6868817` (2026-11-01) · Google Cloud AI Research and Northwestern, paper of 2026-10-09 · executors for OpenCode and Codex · "not an officially supported Google product" | Automatic editing of an agent harness (prompts, tools, memory, skills) with frozen weights | Useful idea for later evaluation of the project's own configuration | Research code; benchmark runs cost compute; self-grading can keep bad edits (noted by its own failure analysis) | — | — | **Reference** |
| ECC `agentic-os` skill (Agentic OS guide, Laura Álvarez) | In ECC `4adeee6` (ECO-003, selective) · install: `npx skills add affaan-m/everything-claude-code --skill agentic-os --agent claude-code` · kernel `CLAUDE.md`, `agents/`, `.claude/commands/`, `scripts/`, `data/` | A folder pattern for a persistent personal agent system on Claude Code | Useful layout ideas for the operational configuration now kept in this repository (ADR-007, RPT-012 §6) | Claude Code-centred; the repository already has its own structure | `docs/project/automation-flows.md` | Platform-Specific (Claude Code) | **Reference**; its folder pattern informs the configuration layout of this repository (RPT-012 §6) |

### 3.5 Security (decision 3)

| Resource | Facts (2026-12-06) | Role | Risks | Decision |
|----------|--------------------|------|-------|----------|
| ZAP (`zaproxy/zaproxy`, "ZAP by Checkmarx") | Apache-2.0, no paid tier; Docker images (`zaproxy/zap-stable`, `bare`); packaged scans: Baseline (time-limited spider, passive only) and Full (spider, optional AJAX spider, active scan); YAML Automation Framework; official GitHub Actions; recent support for scanning MCP servers | Main DAST tool: Baseline scan against the local app in every web project; Full scan only against apps the maintainer owns, in a local environment | Active scans send attack traffic: never against third-party sites; reports can contain sensitive data (keep them out of public issues); Docker on a light laptop's 11 GiB is tight | **Adopted (decided).** Practical coverage validated in Phase 8; documented, not tested until then |
| Nuclei (`projectdiscovery/nuclei`) | MIT; Go binary or Docker; community YAML templates downloaded and updated from GitHub (`-ut`); optional ProjectDiscovery cloud tier | Complementary template scans (known CVEs, misconfigurations, exposed files) after ZAP | Template updates use the network; the cloud tier is not needed (keep it off); same rule on targets as ZAP | **Selective (decided):** complementary scans of the maintainer's own apps |
| Darkmoon (`ASCIT31/Dark-Moon`) | GPL-3.0; autonomous AI pentest platform; Docker, Docker Compose and an LLM key, local models through Ollama or llama.cpp; tools behind an MCP layer; paid Pro tier for fixes; no published releases when reviewed by the press (2026-07) | Experimental alternative to an AI pentester | Same costs as Strix: strong model, long agent loops, active exploitation | **Reference (decided)** |
| Strix (`usestrix/strix`) | Apache-2.0 · `8215c77` · Docker plus an LLM key | — | Strong model needed; active exploitation; `curl \| bash` install | **Rejected (decided):** out of the active ecosystem; no resource file |

### 3.6 Models and platform features from the PDFs

| Source | Verified facts | Proposal |
|--------|----------------|----------|
| Nemotron 3 Ultra with OpenCode (PDF) | 550B total, 55B active (MoE), 1M context, released 2026-06-04; model license OpenMDW-1.1; build.nvidia.com free endpoint governed by the **NVIDIA API Trial Terms** (a trial for prototyping, not a permanent tier); OpenRouter's free route says use is logged and used to improve NVIDIA products; tool calling supported; cannot run on a test machine (weights far above 31 GiB). Also listed free in OpenCode Zen. The PDF's OpenCode config uses the `@ai-sdk/openai-compatible` provider with `https://integrate.api.nvidia.com/v1` | **MDL-008 selective:** long-context or heavy-reasoning fallback for public or personal non-sensitive code only (ADR-006 privacy rule); limits are not published — re-check per ADR-006 |
| Claude Code advisor mode (PDF) | Official and **experimental**: `/advisor`, `--advisor`, `advisorModel`; the executor (Sonnet 4.6+, Opus 4.6+ or Haiku 4.5; Fable 5 from v2.1.170) consults a stronger model server-side; Anthropic API and subscriptions only (not Bedrock, Vertex or Foundry); `CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1` turns it off. Anthropic reports Sonnet + Opus advisor at +2.7 points on SWE-bench Multilingual with lower cost per task than Sonnet alone. The PDF says telemetry opt-out also disables the advisor: **not confirmed** in the official page read | Not a resource: a PLT-002 feature. Add to PLT-002 notes and use in RPT-012 (option C) |
| Agentic OS (PDF) | See 3.4 | Reference |
| CLI-Anything (PDF) | Matches PLG-021 | Note CLI-Hub |

### 3.7 Dependency vulnerability scanning (decision 7)

The existing checks (Semgrep, Gitleaks, SkillSpector, review skills) look at the project's own code and secrets; none checks the **dependencies** against known vulnerability databases. The evaluation confirms the capability complements the existing controls.

| Tool | Facts (official documentation, 2026-12-06) | Network and privacy | Proposal |
|------|--------------------------------------------|---------------------|----------|
| OSV-Scanner (`google/osv-scanner`) | Apache-2.0; Go; 11+ ecosystems and 19+ lockfile types (npm, pip, yarn, Maven, Go modules, Cargo, Composer…); containers; license checks; `fix` for npm | Queries OSV.dev by default; official **offline mode** scans against a downloaded database and sends nothing | **UTL-034 adopted (confirmed 2026-12-06):** one check for every domain; offline mode for private repositories |
| pip-audit (PyPA) | Apache-2.0; audits environments, requirements files and `pyproject.toml`; services PyPI (default) or OSV; CycloneDX SBOM; `--fix` | Sends package names and versions to PyPI or OSV | **UTL-035 selective (confirmed 2026-12-06):** Python projects that need `--fix` or an SBOM |
| `npm audit` | Part of npm; no resource file | Posts the package tree (names and versions) to the configured registry | **Check in ADR-015 (confirmed 2026-12-06):** JavaScript projects; no new resource |

### 3.8 Guides and pages

| Source | Result | Proposal |
|--------|--------|----------|
| Nico Espinola, "8 repositorios de Obsidian…" | Not reachable | Not recorded; ask the maintainer for the list if wanted |
| AIColega, "IA sin sobrecostes" | Not reachable | Not recorded; the audit (RPT-011 §4) covers cost techniques from official documentation |
| Biblioteca Nexum AI | Not reachable; search did not identify the site | Not recorded |
| HELM Academy | Community with six guides; the two technical ones point to Seed Skill and find-skills, both reviewed here | Not recorded |
| TypeSafe (`docs.typesafe.ai`) | Not reachable | Not recorded |
| ScaleDown (`docs.scaledown.ai`) | Not reachable directly; listed on a model gateway as a paid compression model (US$0.05 per million input tokens, no zero-retention) | Not recorded: sends context to a third party; RPT-011 §4 explains why token removal alone is not cost reduction |
| Seed Skill (`neubauerwilli/seed-skill`) | MIT; German start-up fundraising | Not recorded (out of scope) |
| pixelfx (`patch-gg/pixelfx`) | MIT; pixel-art effects for games | Not recorded (out of scope) |

## 4. Gaps Filled and Not Filled

| Gap | Filled by (if approved) |
|-----|-------------------------|
| Memory installed but undocumented | MCP-028 Engram |
| Mobile skills thin (2) | SKL-064, SKL-066, SKL-067 |
| UI testing with edge data | SKL-065 |
| Understanding existing codebases, resuming work | SKL-068 |
| Shared skill installation (T-125) | UTL-030 |
| Free long-context or reasoning model | MDL-008 |
| Dynamic security testing | UTL-031 ZAP (adopted), UTL-032 Nuclei (selective) |
| Dependency vulnerability scanning | UTL-034 OSV-Scanner, UTL-035 pip-audit, `npm audit` (confirmed) |

## 5. Notes for the Architecture Review

1. Engram is the decision with the widest effect: it becomes the memory layer of RPT-012.
2. License rule decided on 2026-12-06 and added to ADR-010.
3. Mobile remains the thinnest domain even with four new skills.
4. ZAP and Nuclei change ADR-015: dynamic checks and dependency checks per domain.

## 6. Sources Consulted

Repositories at the commits listed above; `code.claude.com/docs/en/advisor`; `platform.claude.com/docs/agents-and-tools/tool-use/advisor-tool`; `claude.com/blog/the-advisor-strategy`; `build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b`; `docs.api.nvidia.com/nim/reference/nvidia-nemotron-3-ultra-550b-a55b`; `openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b:free`; `opencode.ai/docs/zen`; Harness² coverage (KDnuggets, NYU Shanghai RITS, remio.ai); `github.com/UseStrix/strix` and PyPI `strix-agent`; `zaproxy.org/docs/docker` (Baseline scan, about); `github.com/projectdiscovery/nuclei`; `github.com/ASCIT31/Dark-Moon` and press coverage (Help Net Security, Cyber Security News); `google.github.io/osv-scanner` (offline mode); `pypi.org/project/pip-audit`; `docs.npmjs.com/cli/commands/npm-audit`; Understand Anything repository; Obsidian MCP server listings (mcpservers.org); the four PDF guides supplied by the maintainer. All read on 2026-12-06.
