# Changelog

All notable changes to this project will be documented in this file.

---

## [Unreleased]

### Added

- `ai_dev_setup.py install agents` (T-125, ADR-024 section 6): first install step; renders the global agents listed in `scripts/setup/manifest.toml` into a temporary folder and shows which files are new, changed or the same; with `--apply` asks for confirmation, backs up replaced files and deletes nothing; not tested on the reference machines yet; `docs/setup/README.md`, `scripts/README.md`, status file.
- `scripts/ai_dev_setup.py check` and `scripts/setup/manifest.toml` (T-125, ADR-024): read-only check of a machine against the tested setup steps (prerequisites, OpenCode 2, Claude Code, Gitleaks, OSV-Scanner, Superpowers, CC Safety Net, Understand Anything, Engram and Git Sync, permission rules, model tiers, global agents, local model on the GPU workstation profile); `docs/setup/README.md` section Check a Machine; `scripts/README.md`; status file.
- ADR-024 — Setup Installer Layout and Manifest (T-125): `scripts/ai_dev_setup.py` in Python with the standard library only, a TOML manifest in `scripts/setup/`, a read-only `check` command first and then one install step per change; amends ADR-007 section 5.
- `scripts/render_agents.py` (T-135, ADR-019): renders Claude Code and OpenCode 2 agent files from the source file, commit and model tier recorded in the AGT and SAG records, into a folder outside the repository.
- `MDL-009` NVIDIA API catalog (adopted): free trial endpoints of build.nvidia.com; Nemotron 3.5 Lightning and Nemotron 3.5 Super VL tested on OpenCode 2.
- `MCP-030` Obscura (adopted on 2026-12-07; standard build without stealth), `PLG-027` Claude Octopus and `PLG-028` Codex Plugin for Claude Code (references): resource files for three references of RPT-004 that had none.
- ADR-018 — Optimization Phase: Phase 9 added after Phase 8 with T-130 to T-134 (architecture, documentation, scripts, automation and workflows, catalog consultation on GitHub).
- `research/reports/RPT-014-subagents.md` (Phase 8, first step) and its review: subagent mechanics of the five platforms; `SAG-001` to `SAG-005` Superpowers workflow subagents (recorded), `SAG-006` to `SAG-028` task subagents (`SAG-022` selective, the rest adopted) and agents `AGT-041` FastAPI Reviewer, `AGT-042` Django Reviewer and `AGT-043` Bash Pro; references and rejections recorded.
- ADR-019 — Subagent Layer (prefix `SAG`, Invocation row, one source format with per-platform adapters); ADR-020 — Model Assignment by Provider (option C for paid providers, B or C for free and open-source models, A as fallback); ADR-021 — Grok Build as the Fifth Target Platform (formerly Cursor).
- Tasks T-135 (subagent and agent renderings) and T-136 (free and open-source models per tier and role).
- ADR-022 — Public Project Scope: no personal environment data in the repository; `docs/setup/requirements.md` with general requirements and two reference machine profiles (GPU workstation, light laptop).
- ADR-023 — Multiple Profiles per Project: a project declares several profiles; skills of all of them are available, agents, subagents and MCP servers are activated per session (`ai-dev start --profile`).

### Changed

- Setup check tested on both reference machine profiles (2026-12-08, T-125): every applicable component OK except OpenCode 2, whose version pattern did not match `opencode v2.4.5`; pattern corrected in `scripts/setup/manifest.toml`; `docs/setup/README.md`; status file.
- Setup status corrected (2026-12-08): `docs/setup/README.md` marks OpenCode 2 and Claude Code as tested, records the model results and no longer says tests are paused; T-123 names Grok Build instead of Cursor and records the tests; Python 3.11 or later in `docs/setup/requirements.md`; T-125 in progress; status file.
- T-135 global install tested (2026-12-08): the 18 cross-cutting subagents and `AGT-014` copied into the user agent folders of OpenCode 2 and Claude Code on both test machine profiles and listed by both platforms (`PLT-001`, `PLT-002`); T-135 stays in progress for the Codex CLI, Gemini CLI and Grok Build adapters; status file.
- `scripts/render_agents.py` for the full rendering (T-135): file names from the resource files, read-only by category when the source has no `tools` field, built-in names refused, AGT-014 and SAG-022 Python adaptations appended, `--cross-cutting` selection; usage guide: cross-cutting subagents and AGT-014 installed globally, domain agents kept in a local library until T-128; status file.
- T-135 pilot (2026-12-08): `SAG-006` Code Explorer and `AGT-014` Security Reviewer tested on Claude Code and OpenCode 2 (read-only kept; on OpenCode the main agent misreported a blocked file write as done), `SAG-024` rendered only; `PLT-002` notes the removal of the `/agents` wizard; status file (T-135 in progress).
- T-104 round 2 (2026-12-08, light laptop profile, short form) and `MOD-001` CC Safety Net tested on OpenCode 2 and Claude Code on both profiles (renamed `cc-safety-net`; OpenCode 2 install with `opencode plugin add`); rounds 3 to 6 of the compatibility protocol now run on demand; `ECO-002`, `PLT-001` and `PLT-002` round 2 notes; status file.
- T-136 `main` model moved to Gemini 3.5 Flash-Lite (2026-12-08) because the free Gemini 3.6 and 3.8 Flash models refused requests with "high demand": ADR-020, usage guide, `MDL-006`. Shell permission rules applied and tested after round 1 in `PLT-001` (OpenCode 2 `shell` rules) and `PLT-002` (Claude Code Manual mode, allow and deny lists); Claude Code Bash sandbox documented in `PLT-002`; status file.
- T-104 round 1 (2026-12-08, GPU workstation profile): base profile tested on OpenCode 2 and Claude Code on a scratch project. `SKL-068` Understand Anything: native on Claude Code with pnpm, partially compatible on OpenCode (its analysis agents are not installed there); `ECO-002` Superpowers skill triggering; `MCP-028` Engram note found across platforms and machines; `UTL-016` Gitleaks and `UTL-034` OSV-Scanner from the terminal; smoke tests in `PLT-001` and `PLT-002` (both ran shell commands without approval under their current settings); Gemini free-tier "high demand" in `MDL-006` and ADR-020; protocol status; status file (T-104 in progress).
- T-127 completed (2026-12-08): Claude Code setup test in `PLT-002` (gateway `env` block in `settings.json` overriding the login, plugin installs, compaction default); `ECO-002` Superpowers and `SKL-068` Understand Anything tested on OpenCode 2 and Claude Code; `MCP-028` Engram tested on Claude Code and Git Sync tested between two machines; Homebrew recorded as the recommended route for the command-line tools in `docs/setup/requirements.md`; status file.
- T-127 OpenCode 2 migration test (2026-12-07): `PLT-001` records the findings (MCP servers listed only under `mcp.servers`, OpenCode 1 plugins and the migrated terminal plugin in `cli.json`, restarting the background service, `opencode auth`, Ollama discovery); `MCP-028` Engram tested on OpenCode 2 with the setup's side effects; status file.
- T-136 local models (2026-12-07): `MDL-002` gpt-oss-20b tested on OpenCode 2 through Ollama, CPU-only (tool use correct, slow); GPU runs through Vulkan failed on an AMD Polaris card with Ollama 0.40.21. `MDL-001` and `MDL-003` record why they were not tested; GPU workstation profile in `docs/setup/requirements.md`; local private fallback in ADR-020 and the usage guide; status file.
- First T-136 result (2026-12-07): option C for OpenCode 2 with hosted free models (`main` Gemini 3.6 Flash, `helper` Nemotron 3.5 Lightning on the `explore` subagent, `escalation` Nemotron 3 Ultra, fallback Nemotron 3.5 Super VL) recorded in ADR-020 and the usage guide; OpenCode 2 test results in `MDL-004` Groq (free tier too small for an agent request), `MDL-005` OpenRouter, `MDL-006` Gemini (free models are Flash and Flash-Lite) and `MDL-008` Nemotron 3 Ultra; status file (T-136 and T-127 in progress), catalog note.
- Usage guide (sections 0, 3, 4 and 13) and RPT-012 section 2 amended by ADR-023; `MET-006` GSD Core: the earlier `get-shit-done` repository is archived and its agents only work inside the GSD workflow; T-128 note.
- Personal environment data removed (ADR-022): `docs/setup/workstation.md` deleted; the `environment` field removed from every resource file, the template, the scripts and the status file; machine names, hardware, operating system, personal tools, local paths, the system repository and named study projects replaced by general wording in reports, reviews, decisions, resource files and guides; ADR-004, ADR-006, ADR-007, ADR-014 and ADR-017 amended; T-89 closed as no longer applicable.
- `research/research-roadmap.md` v2.11 (Phase 8 first step and T-135, T-136; Phase 9), `research/research-sources.md` (Obscura, Claude Octopus, Codex plugin, intake of RPT-014), ADR-014 (amended by ADR-018), RPT-999 browser and subagent guidance, `MCP-002` note on Engram, catalog, indexes and status file.
- ADR-005, ADR-006, ADR-008 and ADR-016 amended; RPT-012 §3 marked as amended by ADR-020.
- `PLT-005` renamed Grok Build (file `PLT-005-grok-build.md`) and the fifth compatibility row of every resource file, the scripts, the resource template and the living documents; reports, reviews and older entries keep the name Cursor.
- `PLT-001` to `PLT-005`: subagent behavior per platform (built-in subagents, delegation, nesting, parallel runs, model and read-only fields); `PLT-004` user-scope agent folder confirmed.
- Seven agent files corrected: Codex CLI needs a TOML agent, not an adapted Markdown file. Adopted and selective agents record `Invocation` and `Model assignment`.
- `docs/project/concepts.md` (subagent definition, `SAG-NNN`), `docs/project/usage-guide.md` (§6a subagents; models by ADR-020), `docs/setup/compatibility-testing.md` (subagent and model-tier checks), resource template and `scripts/new_resource.py` (optional Invocation and Model assignment rows), `scripts/build_catalog.py` (subagents layer).
- Repository renamed from `ai-knowledge-base` to `ai-dev-ecosystem` (ADR-017, T-129): README title, status file (name, repository URL), vision, workstation repository map, catalog page title and bootstrap banner. Historical mentions keep the former name; GitHub redirects the former URL.

---

## [0.8.0] - 2026-12-06 - Phase 7 Final Consolidation

### Added

- `research/reports/RPT-010-new-sources.md` (Phase 7, Iteration 4) and its review: `MCP-028` Engram (already installed, now catalogued), `SKL-064` unslop-anything, `SKL-069` unslop, `SKL-068` Understand Anything, `SKL-065` break-ui, `SKL-066` mobile-native, `UTL-031` ZAP and `UTL-034` OSV-Scanner (adopted); `SKL-067` animate-expo, `UTL-030` skills CLI, `MDL-008` Nemotron 3 Ultra, `UTL-032` Nuclei and `UTL-035` pip-audit (selective); `UTL-033` Darkmoon, `PLG-025` Floorplan, `PLG-026` Oh My OpenAgent, `MCP-029` Basic Memory, `SKL-070` Obsidian Skills, `SKL-071` Logo Design Skill, `REF-008` Harness² and `REF-009` Agentic OS (references). Strix rejected without a resource file.
- `research/reports/RPT-011-ecosystem-audit.md` (Iteration 5) and its review: coverage of the ten domains across every layer, redundancy, token and context techniques per platform, viability without paid subscriptions.
- `research/reports/RPT-012-operational-architecture.md` (Iteration 6) and its review: domain profiles rendered per platform, one model (option A) with options B and C prepared, repository Markdown plus Engram as memory (Obsidian postponed), eight workflows, repository map.
- `research/reports/RPT-013-coverage-closure.md` (Iteration 7) and its review: closure of every partial coverage item with `AGT-034` to `AGT-040`, `SKL-072` to `SKL-075`, `UTL-036` MLflow, `UTL-037` ccusage, `LSP-006` Postgres Language Server, and references `PLT-017` Antigravity CLI and `MET-007` Compound Engineering; usage model (one loop, three lanes, three levels); Gemini CLI kept as a target with API-key access.
- `research/reports/RPT-999-final-recommendation.md` (Iteration 8): decision state, conflicts with when to use each, definitive ecosystem per platform (187 adopted or selective resources), setup order, privacy settings and open items for Phase 8.
- ADR-017 — Repository Map: operational configuration in this repository, no `ai-workspace` in Phase 8, `ai-lab` planned, this repository to be renamed `ai-dev-ecosystem` (T-129).
- `docs/project/usage-guide.md` (how the repository and the ecosystem are used, including the automation of usage) and `docs/setup/compatibility-testing.md` (T-104 protocol for Phase 8).
- Architecture reviews of RPT-010 to RPT-013; tasks T-128 (usage automation) and T-129 (rename).

### Changed

- ADR-006 (model responsibilities: option A), ADR-010 (license evidence rule), ADR-015 (dynamic checks, dependency checks, Postgres Language Server check) and ADR-007 (amended by ADR-017).
- `PLT-004` Gemini CLI re-checked after the 2026-06-18 change; `docs/setup/workstation.md` repository map and Engram link.
- Documentation corrections (not architecture decisions): `MDL-006` Gemini terms (effective 2026-03-23), `MDL-004` Groq training claim marked as unverified, `SKL-001` license evidence; unreachable sources recorded in `research/research-sources.md`.
- `research/research-roadmap.md` v2.10 (Phase 7 in eight iterations; Phase 8 tasks T-128 and T-129), `research/research-sources.md`, catalog, ADR and review indexes, `docs/status/project-status.json` (Phase 7 completed, T-70 closed, 277 resources, domain coverage).

### Added in Iterations 1 to 3

- ADR-006 — Models Layer: `sources/models/` with `MDL-NNN`, dated figures and a 30-day re-check, privacy rule for providers that may train on prompts, Ollama with Vulkan on a GPU workstation and hosted tiers for a light laptop.
- `research/reports/RPT-009-documentation-tools.md` (Phase 7, Iteration 3) and its review: `SKL-056` docs-governance, `SKL-057` living-docs-governance, `SKL-058` The Elements of Style, `SKL-059` avoid-ai-writing, `SKL-060` architecture-decision-records, `SKL-061` changelog-automation, `AGT-029` Docs Architect, `AGT-030` Mermaid Expert, `UTL-028` Vale and `UTL-029` markdownlint-cli2 (adopted); `AGT-031` Doc Updater (selective); `SKL-062`, `SKL-063`, `AGT-032`, `AGT-033` (references). ADR-015 gains documentation checks.
- `research/reports/RPT-008-alternative-platforms.md` (Phase 7, Iteration 2) and its review: alternative agents as non-target platform files, `PLT-006` Qwen Code (selective) and `PLT-007` to `PLT-016` (references); `UTL-022` Emdash Classic and `UTL-023` Orca (adopted), `UTL-024` Claude Squad (selective), `UTL-025` to `UTL-027` (references); `REF-006` OpenClaw and `REF-007` Hermes Agent.
- Models made visible: a Models column in the catalog coverage table, a Models per Machine section in `docs/setup/README.md`, and models in the root README.
- `research/reports/RPT-007-models.md` (Phase 7, Iteration 1) and its review: `UTL-018` Ollama (adopted), `UTL-019` llama.cpp and `UTL-021` colibri (references), `UTL-020` llmfit (selective); `MDL-001` Qwen3-Coder 30B-A3B, `MDL-002` gpt-oss-20b, `MDL-003` Devstral Small 2 (slowness note), `MDL-004` Groq and `MDL-006` Gemini API free tiers (adopted, Gemini under the privacy rule), `MDL-005` OpenRouter free models (selective), `MDL-007` MiniMax (reference).

### Changed in Iterations 1 to 3

- `research/research-roadmap.md` v2.8: Phase 7 in three iterations (models, alternative platforms, consolidation that marks conflicts without removing components). Models update flow designed in `docs/project/automation-flows.md`. Catalog, concepts, `new_resource.py`, ADR index, `research/research-sources.md` v2.3 and status file (Phase 7 in progress, T-121 and T-124 closed); `research/research-sources.md` v2.5; roadmap v2.9 (Phase 7 in four iterations).

---

## [0.7.0] - 2026-12-03 - Phase 6 Additional References

### Added

- `research/reports/RPT-006-additional-references.md` and `docs/reviews/RPT-006-architecture-review.md`, researched with the source intake flow (`scripts/intake_check.py`); resource files written with `scripts/new_resource.py`.
- ADR-016 — Prefixes for References and Prompts: `REF-NNN` in `sources/references/`, `PRM-NNN` in `sources/prompts/`.
- `SKL-054` shadcn/ui skill and `MCP-026` shadcn MCP server (adopted), `MCP-027` OpenAI Docs MCP and `SKL-055` OpenAI Docs skill (selective), `REF-001` to `REF-005` and `PRM-001` (references).

### Changed

- Catalog lists prompts and references; `docs/project/concepts.md`, `sources/README.md`, `scripts/new_resource.py`, ADR index, `research/research-sources.md` v2.2 and `docs/status/project-status.json` (Phase 6 completed, T-60 closed, UI/UX and frontend coverage).

---

## [0.6.0] - 2026-12-03 - Phase 5 Engineering Utilities, Methodologies, LSPs and Workflows

### Added

- Flow scripts (`docs/project/automation-flows.md`): `scripts/intake_check.py` (source intake), `scripts/new_resource.py` and `scripts/check_links.py` (phase research).
- `scripts/validate_status.py` fails when an adopted or selective resource is "Not Verified" on a platform.
- ADR-014 — Setup Phase and Automation Flows in the Roadmap: Phase 8 Setup and Migration (T-127, T-123, T-104, T-125) after Phase 7; T-122 moves into Phase 5.
- `research/reports/RPT-005-engineering-utilities.md`, Iteration 1 (methodologies and utilities), and `docs/reviews/RPT-005-architecture-review.md`.
- `MET-004` OpenSpec (selective), `MET-005` Spec Kit and `MET-006` GSD Core (references), `UTL-008` Claude Code Security Review (reference).
- ADR-015 — Language Servers and Command-Line Checks per Domain: language servers on Claude Code and Cursor, the same command-line checks on every platform, OpenCode 2 formatters on (amends ADR-012).
- RPT-005, Iteration 2 and its review: `LSP-001` to `LSP-005`, `UTL-009` to `UTL-017` (adopted), `PLG-024` Claude Code LSPs (selective); `WKF-001` reviewed and `WKF-002` superseded by `docs/project/how-it-works.md`.
- `docs/project/automation-flows.md`: design of the source intake, phase research, agent-based development and models update flows (T-122).

### Changed

- Phase 5 closure: the 26 candidates resolved (closes T-114): `PLT-001` to `PLT-005` adopted, eleven July conceptual patterns superseded by the adopted components and seven kept as references, the maintainer's own OpenCode agents kept as references until Phase 8; documented compatibility values for the 29 adopted or selective resources that had "Not Verified" (agents on Codex CLI, Gemini CLI and Cursor; Superpowers; ECC; official Claude Code plugins with their equivalents; CLI-Anything; AgentReach).
- Phase 5 completed; T-50 and T-114 closed; `scripts/README.md`, `CONTRIBUTING.md` and the catalog rules updated.
- Reviewed: `MET-001` and `MET-002` (sources recorded, adopted), `UTL-001` MarkItDown (adopted), `UTL-002` Scrapling (selective), `UTL-004` AI Engineering Hub (reference), `UTL-005` ECC rules (source recorded, selective); `MET-003` superseded by ADR-007 and `UTL-003` by `MET-005`. Earlier content kept in each file.
- Catalog: Language servers layer and the checks rule; `sources/README.md` and `docs/README.md` updated; utilities and methodologies coverage for every domain.
- `research/research-roadmap.md` v2.7 (Phase 5 parts, Phase 8), `research/research-sources.md` v2.1; Phase 5 in progress, Phase 8, task phases, utilities and methodologies coverage and resource counts in `docs/status/project-status.json`.

---

## [0.5.2] - 2026-12-03 - Decision Council Skill

### Added

- `SKL-052` Council Review (`ngmeyer/skills`, MIT), adopted: council of five advisors with anonymous peer review, a devil's advocate and a chairman verdict; licensed alternative to `aiwithremy/claude-skills-llm-council`, rejected for having no license (ADR-010).
- `SKL-053` LLM Council (Pawan028, MIT), reference.
- RPT-003, section I2.1 (comparison of council skills) and the matching note in the RPT-003 architecture review.

### Changed

- `research/research-sources.md` v1.9; `domain_coverage` (cross-cutting skills), resource counts and release in `docs/status/project-status.json`.

---

## [0.5.1] - 2026-12-03 - Phase 4 Iteration 2: Mods, Plugins and UI Skills

### Added

- ADR-013 — Mods as Their Own Layer: mods move to `sources/mods/` with `MOD-NNN` IDs; amends ADR-011.
- RPT-004, Iteration 2 and its review addendum: mods `MOD-013` to `MOD-029` (seven adopted, Ponytail selective, nine references), plugins `PLG-021` CLI-Anything and `PLG-022` AgentReach (adopted) and `PLG-023` Agent-Reach (reference), utilities `UTL-006` SkillSpector (adopted) and `UTL-007` FreeLLMAPI (reference), MCP servers `MCP-023` to `MCP-025` (references), OpenCode 2 equivalents and gaps, and exclusions with reasons.
- RPT-003, Iteration 2 and its review addendum: UI design and motion skills `SKL-037` to `SKL-047` (adopted) and `SKL-048` to `SKL-051` (references); Stageshow rejected (no license).
- Catalog: Mods layer, and the rule to scan skills and plugins with SkillSpector before installing them.
- ADR-012 — OpenCode 2 as the OpenCode Target: OpenCode 1 out of scope, compatibility review of every adopted layer on OpenCode 2, recommended configuration (permissions for secrets, outside-project access and repository changes; plugins; MCP credentials; agent fields; no LSP), and workstation migration notes. Amends ADR-005 and ADR-011.
- Open task T-127 (migration of the test machines to OpenCode 2); known gap: no language server runtime on OpenCode 2.
- Documentation restructured around one place per fact: `docs/README.md` (documentation map and former locations), `docs/project/` (`vision.md`, `how-it-works.md`, `concepts.md`) and `docs/setup/` (`README.md`, setup state; `workstation.md`, current machines).
- `scripts/build_catalog.py`: generated catalog `sources/CATALOG.md` (decisions per layer, coverage by domain, platform compatibility, rules for every resource), local interactive `build/catalog.html` (not tracked, not published) and JSON output; `scripts/update_indexes.sh` runs it.

### Changed

- `PLT-001` component organization rewritten for OpenCode 2 (agents, commands, plugins, MCP servers, permissions, themes, language servers, `cli.json`).
- OpenCode compatibility evidence updated for OpenCode 2 in `ECO-002`, `PLG-003`, `PLG-004`, `PLG-005`, `PLG-012`, `PLG-013` and seventeen agent files; `PLG-011` points to the native themes.
- `PLG-014` OpenCode Light Themes rejected (maintainer decision of 2026-12-03): OpenCode 1 theme format; OpenCode 2 native themes are used instead.
- `research/research-environment.md` v1.3, `research/research-roadmap.md` v2.5 (LSP note for Phase 5) and `research/research-sources.md` v1.7 (OpenCode 2 documentation, OpenAgentsControl out of scope until it supports OpenCode 2, intake register).
- Component registry, traceability matrix, ADR index and resource counts updated; T-123 next step updated.
- `README.md` rewritten around the three steps (research, decide, set up) and the setup goal; `AGENTS.md` is the single home of commit and change rules; `CONTRIBUTING.md` holds resource rules and the conventions.
- Resource files use the At a Glance layout (Summary, At a Glance, Platform Compatibility visible; the rest in a Details block); sentences repeated in many files are replaced by the catalog's Rules for Every Resource, and Purpose sections identical to the Summary are removed (`templates/resources/resource-template.md` updated). `MCP-014`, `MCP-016` and `MCP-017` domains aligned with `domain_coverage`.
- `PLG-003` to `PLG-014` renumbered as `MOD-001` to `MOD-012` (ADR-013; table in ADR-013 and `docs/README.md`); entries above use the IDs of the day.
- `research/research-sources.md` v1.8: Iteration 2 sources, intake register of 2026-12-03, shadcn/ui and Lucide as Phase 6 candidates. `docs/project/concepts.md`, `sources/README.md`, ADR index and `domain_coverage` updated for mods and the new components.
- `research/research-protocol.md` v2.0 (new inputs, evaluation criteria and KES, ADR-004 decisions, phases of the roadmap); `research/research-roadmap.md` v2.6; `docs/decisions/README.md` lists the components each ADR governs; `templates/decisions/adr-template.md` follows the current ADR format; `scripts/bootstrap.sh` creates the current folders.

### Removed

- `research/research-goals.md`, `docs/architecture/` (README, conventions, evaluation criteria, glossary, taxonomy, repository workflow), `docs/reviews/component-registry.md` and `docs/reviews/traceability-matrix.md`: content moved as listed in `docs/README.md` (Former Locations). `research/research-context.md` and `research/research-environment.md` became `docs/project/vision.md` and `docs/setup/workstation.md`; the list of research gaps of 2026-07-02 was dropped (covered by the roadmap).
- Unused templates (comparison, checklist, roadmap, analysis). `docs/reviews/ECC-adoption-rationale.md` archived in `research/archives/` (superseded by ADR-002).

---

## [0.5.0] - 2026-12-02 - Phase 4 Plugins, MCP Servers and Mods

### Added

- `research/reports/RPT-004-plugins-mcps-mods.md` — Phase 4 report: Claude Code mods and their ecosystem (community catalogue of 11,139 entries), OpenCode interface plugins, portability of mods to the other platforms, official plugins and MCP servers per development domain.
- `docs/reviews/RPT-004-architecture-review.md` and ADR-011 — Plugin, MCP Server and Mod Layer: cross-environment tools, interface mods paired between Claude Code and OpenCode, six official Claude Code plugins and fifteen MCP servers; rules on licenses, review of executable code, AI attribution and credentials.
- `sources/plugins/PLG-003` to `PLG-020` and `sources/mcps/MCP-012` to `MCP-022`; open task T-126 (KES of the Phase 4 sources).

### Changed

- Phase 4 renamed "Plugins, MCP Servers and Mods" (`research/research-roadmap.md` v2.4; report renamed `RPT-004-plugins-mcps-mods.md`).
- `PLG-001` selective, `PLG-002` reference, `MCP-004` to `MCP-007` adopted; indexes, component registry and traceability matrix updated; resource counts recomputed; `domain_coverage` plugins and MCP layer selected for the ten domains. T-40 completed. Phase 4 completed.
- `research/research-sources.md` v1.6: 23 sources added, 2 discarded, 1 deprecated, Phase 4 intake register.

---

## [0.4.0] - 2026-12-02 - Phase 3 Skills

### Added

- `sources/skills/SKL-009` to `SKL-036`: resource files of 28 adopted skills (ADR-010); compatibility documented, not tested.
- `research/reports/RPT-003-skills.md` — Phase 3 report: 941 skills catalogued in 16 sources, 110 candidates compared across the ten development domains, security and license review, skills.sh and its CLI.
- `docs/reviews/RPT-003-architecture-review.md` — KES per source and 29 selected skills.
- ADR-010 — Skill Layer Composition: Superpowers workflow skills plus 29 domain skills; license rule for skills (OSI-approved, or CC BY or CC BY-SA for skill content).

### Changed

- `research/research-sources.md` v1.5 (eight skill sources added, Skills.sh researched, Phase 3 intake register) and `research/research-roadmap.md` v2.3.
- `domain_coverage`: skills layer selected for the ten domains; cross-cutting entry added. T-30 completed.
- `SKL-001` (karpathy-skills) updated as adopted; `SKL-006` (caveman) and `SKL-007` (prompt-master) marked as reference; `SKL-002` to `SKL-005` linked to concrete components; skills index, component registry and traceability matrix updated; resource counts recomputed. Phase 3 completed.

---

## [0.3.0] - 2026-12-02 - Phase 2 Agents

### Added

- `sources/agents/AGT-010` to `AGT-028`: resource files of the nineteen standalone agents of ADR-008 and ADR-009 (`decision: adopted`, `research_status: reviewed`); compatibility documented, not tested.
- `research/research-sources.md` v1.2: source intake of 2026-12-01 (29 new sources; new sections for alternative coding agents, development environments (ADE/IDE), general-purpose agents and models pending ADR-006; a Guides section; and a Source Intake Register with the outcome of every received link and of the alternatives search).
- `PLT-002`: mods in the Component Organization section.
- Open tasks T-120 to T-124 in `docs/status/project-status.json` (extended Phase 2, Models, automation flows, setup guides, evaluation of alternative coding agents and ADEs).
- `research/reports/RPT-002-agents.md`: Iteration 2 (2026-12, T-120). Re-verifies the seven Phase 2 sources, adds wshobson/agents, VoltAgent/awesome-claude-code-subagents, 0xfurai/claude-code-subagents, davepoon/claude-code-subagents-collection and darrenhinde/OpenAgentsControl, compares roles with `AGT-001` to `AGT-009`, Superpowers and ECC, records a security review and preliminary KES inputs, and lists five discarded sources. Iteration 1 is unchanged; its Multica license entry is corrected in Iteration 2.
- ADR-009 — Development Domain Coverage: ten development domains (backend, UI/UX design, frontend, cybersecurity, AI engineering, machine learning, data analysis, data engineering, DevOps and infrastructure, mobile), a coverage rule for every later phase, and twelve domain agents added to ADR-008 (nineteen in total).
- `research/reports/RPT-002-agents.md`: Iteration 3 (development domains): domain inventory, seven new sources checked, comparison of 63 candidates and twelve agents selected; Iteration 3 addendum in the RPT-002 architecture review.
- `domain_coverage` in `docs/status/project-status.json` (domain × layer matrix) and its vocabulary in `docs/status/README.md`.
- `docs/reviews/RPT-002-architecture-review.md` — architecture review of both RPT-002 iterations: KES per source, full-text comparison of 51 candidate agents, seven standalone agents selected, OpenAgentsControl evaluated as a reference, Multica rejected.
- ADR-008 — Agent Layer Composition: Superpowers' workflow subagents plus seven standalone agents (`planner`, `code-reviewer`, `tdd-guide`, `python-reviewer` and `security-reviewer` from ECC; `sql-pro` and `debugger` from wshobson/agents).
- ADR-007 — Platform Setup Automation in This Repository: the setup of the target platforms and adopted components, and the platform adapter files, live in this repository; only tested steps are automated. Open task T-125.

### Changed

- Phase 2 (Agents) completed: `AGT-001` to `AGT-009` linked to their concrete components, `sources/agents/README.md` regenerated, `docs/reviews/component-registry.md` and `docs/reviews/traceability-matrix.md` updated, resource counts recomputed in `docs/status/project-status.json`; T-25 and T-26 completed.
- ADR-005 is amended by ADR-007 (location of platform setup and adapter files); its original text is kept.
- `research/research-context.md` v1.2 and `research/research-environment.md` v1.2: this repository hosts the setup automation; `ai-workspace` has no defined purpose yet.
- Scope statements aligned with ADR-007 in `README.md`, `AGENTS.md`, `scripts/README.md`, `docs/architecture/repository-workflow.md`, `templates/resources/resource-template.md`, `ECO-003` and `PLT-001` to `PLT-005`.
- `research/research-sources.md` v1.3: five agent sources added, Multica license recorded (not OSI-approved), Trifecta Perfecta moved to Guides, and an intake register for 2026-12-02.
- `research/research-roadmap.md` v2.1: Phase 2 lists the Iteration 2 sources.
- `research/research-goals.md` v2.2 (Development Domains), `research/research-context.md` v1.3, `research/research-roadmap.md` v2.2 (Phase 2, Iteration 3) and `research/research-sources.md` v1.4 (five domain sources added, two discarded, intake register).
- ADR-008 is amended by ADR-009; its original text is kept. T-25 covers nineteen agents.
- Open tasks: T-20, T-23 and T-24 completed (Phase 2 research, review and ADR-008); T-25 and T-26 updated.
- `research/research-sources.md`: Multica marked as rejected.
- Open tasks: T-120 completed (RPT-002 Iteration 2); T-20 covers both iterations; T-23 reviews both.
- Open tasks: T-123 in progress (setup hub in the project dashboard), next step of T-124 and T-104 updated; T-91 (implementation in `ai-workspace`) replaced by T-125.

### Removed

- Guides from the source list of `research/research-sources.md` (Claude Skills Guide, Claude Power User Guide, Claude Code Pro Setup, Google Document); they remain mentioned in its Guides section.
- Trifecta Perfecta from the Agents section of `research/research-sources.md` (it is a guide); it remains mentioned in the Guides section.

---

## [0.2.0] - 2026-11-24 - Architectural Reconciliation

### Removed

- `sources/skills/SKL-008-placeholder.md` (empty placeholder; ADR-004).

### Added

- Versioning policy in `docs/architecture/repository-workflow.md` (Branches and Versions) and the `release` section of `docs/status/project-status.json`.
- `AGENTS.md` (instructions for AI coding agents), `.githooks/commit-msg` (rejects AI attribution in commit messages) and a Commit Messages section in `CONTRIBUTING.md`.
- `scripts/validate_status.py` — checks `docs/status/project-status.json` against the repository (standard library only).
- `docs/status/project-status.json` — canonical project status (AD-4): phases, ADRs, reconciliation plan and discrepancies, open tasks and resource counts. `docs/status/README.md` defines its update rules and vocabularies.
- Component Organization section in `PLT-001` to `PLT-005` (`sources/platforms/`): locations, formats, discovery rules and scope of instruction files, skills, agents and subagents, plugins or extensions, and MCP servers, from official documentation; documented, not tested (ADR-005).
- `sources/platforms/PLT-005-cursor.md` — Cursor, the fifth target platform (ADR-005).
- ADR-004 — Resource Lifecycle and Status Vocabulary (`research_status`, `decision`, `environment`, `kind`).
- ADR-005 — Multi-Platform Component Model (shared components, platform-specific components, adapter requirements, compatibility matrix with evidence, component organization per platform).
- `research/research-sources.md`: MCP Servers section, starting from the installed MCP servers.
- `docs/architecture/evaluation-criteria.md`: definition of the Knowledge Extraction Score (KES).
- `research/reports/RPT-002-agents.md` — Phase 2 report, pending architecture review.
- `research/archives/phase-2-agents-extraction-prompt.md` — Phase 2 extraction prompt, archived verbatim from `scripts/README.md`.

### Changed

- `docs/status/project-status.json`: `branches` (branch heads, which went stale with every commit) replaced by `release` (current version and branch policy); `scripts/validate_status.py` checks it against the CHANGELOG.
- History of `develop`: the AI attribution lines were removed from three commit messages (rewritten as 8c2e940, ca0539f and 9f64e50, same content, authors and dates).
- `docs/status/project-status.json`: R3d and D-18 linked to ca0539f; evidence recorded for D-21 and D-22; T-115 closed. `docs/status/README.md`, `docs/architecture/repository-workflow.md` and `scripts/README.md` describe the validator.
- PLT-002, PLT-003 and PLT-004: Official Documentation points to each platform's documentation site (T-115); the previous values are kept in Notes.
- `docs/architecture/repository-workflow.md`: commits that change the project state also update `docs/status/project-status.json`. `README.md`: `docs/` includes the project status.
- PLT-001: Last Review updated to 2026-11-18. PLT-005: note updated to point to its Component Organization section.
- All 47 resource files migrated to ADR-004 and ADR-005: YAML front matter (`id`, `kind`, `research_status`, `decision`, `environment`, `evidence`), the `Status` section removed, and a Platform Compatibility matrix with every value `Not Verified` (the previous unverified ratings are kept in a "Declared" column). Adoption texts without supporting evidence are renamed "Adoption Note (recorded before ADR-004, without supporting evidence)".
- `templates/resources/resource-template.md`: front matter of ADR-004, compatibility matrix and adapter requirements of ADR-005, evaluation table aligned with the KES, and the same section structure as the resource files (its first heading previously produced a wrong index title).
- PLT-002, PLT-003 and PLT-004 describe their platform as a target with the same compatibility priority (AD-5); priority set to High; previous notes kept as history.
- Overlapping resources linked in Related Resources (spec-driven development, browser automation, memory, review and validation).
- `docs/reviews/component-registry.md`: lists only decided resources and uses the ADR-004 vocabulary.
- `docs/architecture/conventions.md` and `CONTRIBUTING.md`: required metadata follows ADR-004 and ADR-005.
- `research/research-roadmap.md` v2.0: seven phases (Plugins and MCP Servers; Engineering Utilities, Methodologies, LSPs and Workflows; Additional References; Final Consolidation).
- `research/research-environment.md` v1.1: the five target platforms have the same compatibility priority; OpenCode is the current primary platform; `ai-workspace` is not created yet.
- `research/research-goals.md` v2.1: numerical limits in ADRs apply to adoption, not to research.
- `research/research-context.md` v1.1: the end state is materialized by the system setup and `ai-workspace`; this repository does not set up AI platforms.
- `research/research-sources.md` v1.1: target platforms with equal priority.
- `docs/architecture/repository-workflow.md` is now the canonical workflow (phase execution, project lifecycle and resource lifecycle). `README.md`, `research/README.md`, `sources/README.md`, `docs/decisions/README.md` and `docs/reviews/README.md` link to it.
- `scripts/README.md` rewritten to describe the actual scripts and the six `lib/` modules.
- `README.md` and `research/README.md` describe the current directory structure.
- `docs/reviews/README.md` lists both RPT-001 reviews and the supporting documents.
- `docs/architecture/conventions.md`: workflow prefix `WKF-` (was `WRK-`) and methodology prefix `MET-`.
- `docs/architecture/taxonomy.md`: added Workflows, Prompts and References.
- Verified repository URLs in MCP-004, MCP-005, MCP-006, MCP-007 and PLT-001 to PLT-004.

### Fixed

- `scripts/bootstrap.sh` no longer overwrites a non-empty `.gitignore`, and creates directories and files under the repository root regardless of the working directory.

### Previously unrecorded (2026-07-02 to 2026-07-03)

- ADR-001, ADR-002 and ADR-003 with the RPT-001 architecture reviews.
- `research/reports/RPT-001-ecosystems.md` and the extraction of resources into `sources/`.
- `research/research-goals.md` v2.0 (no quantitative limits).
- `scripts/update_indexes.sh` and the `scripts/lib/` refactor.

---

## [0.1.0] - Initial Foundation

### Added

- Repository structure.
- Bootstrap system.
- Initial documentation.
- Templates.
- Research architecture.
