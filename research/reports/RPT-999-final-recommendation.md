# RPT-999 — Final Recommendation

**Phase 7, Iteration 8 (formerly Iteration 4) · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** review of every report (RPT-001 to RPT-013), the conflicts between adopted components with when to use each, and the definitive ecosystem of each target platform as the input of Phase 8 (setup). By the maintainer's decision of 2026-12-03, overlapping components are marked, not removed.

**Date:** 2026-12-04, revised 2026-12-06 (version 2: new sources, audit and operational architecture)
**Status:** accepted on 2026-12-06; Phase 7 closed in version 0.8.0. Section 0 records the decision state at closing.

---

## 0. Decision State (2026-12-06, revision 3)

Four kinds of items are kept apart: what was approved before 2026-12-06, the maintainer's decisions of 2026-12-06, the decisions at closing, and documentation corrections (which are not architecture decisions).

### 0.1 Approved and recorded

- Everything decided in RPT-001 to RPT-009 and their architecture reviews: 160 adopted or selective resources, five target platforms, models layer (ADR-006), Phase 8 (ADR-014), checks per domain (ADR-015), setup automation in this repository (ADR-007).
- Overlaps are marked with when to use each, not removed (2026-12-03).

### 0.2 Decided by the maintainer on 2026-12-06

| # | Decision | Where |
|---|----------|-------|
| 1 | Adopted: SKL-064 unslop-anything (web and mobile; local scanner only, research scripts never run automatically), SKL-069 unslop (web; CC BY 4.0 attribution kept), SKL-068 Understand Anything (base of every profile, on demand, `.ua/` out of Git); unchanged proposals: MCP-028 Engram, SKL-065 break-ui, SKL-066 mobile-native adopted; SKL-067 animate-expo, UTL-030 skills CLI, MDL-008 Nemotron 3 Ultra selective; other references as proposed | RPT-010 §0, §3 |
| 2 | SKL-001 stays adopted; an explicit license declaration in the README or a manifest is valid evidence without a LICENSE file; no declaration, no license assumed | ADR-010 (amendment) |
| 3 | Strix rejected; UTL-031 ZAP adopted (main DAST tool, documented, not tested until Phase 8); UTL-032 Nuclei selective; UTL-033 Darkmoon reference | RPT-010 §3.5; ADR-015 (amendment) |
| 4 | Option A (one model) active in the first Phase 8 configuration; B and C documented and ready; nothing extra turned on automatically | RPT-012 §3; ADR-006 (amendment) |
| 5 | Obsidian postponed; repository Markdown and Engram adopted as the memory architecture; Obsidian-related options kept documented | RPT-012 §4 |
| 6 | No `ai-workspace` in Phase 8; operational configuration in this repository; AI experimentation repository planned, not created; names decided later on 2026-12-06 (item 13) | RPT-012 §6; ADR-017 (accepted) |
| 7 | Dependency vulnerability scanning: UTL-034 OSV-Scanner adopted, UTL-035 pip-audit selective, `npm audit` as a check (confirmed later on 2026-12-06) | RPT-010 §3.7; ADR-015 |
| 8 | ADR-017 (repository map) and the amendments of ADR-006, ADR-010 and ADR-015 accepted | ADRs |
| 9 | PLT-004 Gemini CLI re-check delegated to the research: stays a target with API-key access, last in the setup order; PLT-017 Antigravity CLI reference | RPT-013 §4 |
| 10 | Every partial coverage item is closed before Phase 7 closes | RPT-013 |
| 11 | RPT-013 selection approved as proposed (AGT-034 to AGT-040, SKL-072 to SKL-075, UTL-036, UTL-037, LSP-006; references PLT-017, MET-007) | RPT-013 §3 |
| 12 | Usage model validated (loop, lanes, levels); its use must be automated: launcher `ai-dev`, project template, git hooks, Engram plugin, weekly usage report (T-128, Phase 8) | RPT-013 §6.5; usage guide §0, §13 |
| 13 | Names: this repository becomes `ai-dev-ecosystem` and the experimentation repository `ai-lab`; rename after Phase 7 closes (T-129) | ADR-017 §2; RPT-012 §6.3 |

### 0.3 Decisions at closing (2026-12-06)

| Item | Decision |
|------|----------|
| Per-domain profiles rendered per platform in this repository | Approved (RPT-012 §2) |
| Compatibility test protocol for Phase 8 | Approved (`docs/setup/compatibility-testing.md`) |
| Pilot of the `base` profile before closing | Declined: cross-platform compatibility closes as *partial, ready to test*; tests start in Phase 8 (T-104) |
| Usage guide | Approved as the base of the Phase 8 manual; automation of usage in T-128 |

### 0.4 Documentation corrections (not architecture decisions)

| # | Item | Result of the re-check (2026-12-06) |
|---|------|-------------------------------------|
| 1 | "AgentReach" in `domain_coverage` | **No change needed:** it is PLG-022 AgentReach (`bojieli/agentreach`, adopted), not PLG-023 Agent-Reach (`Panniantong/Agent-Reach`, reference). RPT-011 corrected |
| 2 | MDL-006 Gemini terms | Updated to the terms effective 2026-03-23 |
| 3 | MDL-004 Groq training claim | Marked as not verified against an official source |
| 4 | SKL-001 license | Both declarations and the missing LICENSE file recorded |

Sources reviewed but not reachable (pending; no negative assessment implied): Omega Agent Orchestration, AIColega, Biblioteca Nexum AI, TypeSafe and the Nico Espinola article.

---

## 1. What the Research Decided

| Phase | Report | Main decisions |
|-------|--------|----------------|
| 1 | RPT-001 Ecosystems | Superpowers as the primary methodology (ADR-001); ECC as a curated library (ADR-002); GStack as reference only (ADR-003) |
| 2 | RPT-002 Agents | Agents by domain from ECC and wshobson (ADR-008) |
| 3 | RPT-003 Skills | Skills by domain, licenses required (ADR-010); UI design skills; Council Review |
| 4 | RPT-004 Plugins, MCP servers and mods | Plugin, MCP and mod rules (ADR-011); OpenCode 2 as the OpenCode target (ADR-012); mods as their own layer (ADR-013) |
| 5 | RPT-005 Engineering utilities | Methodologies and utilities; Phase 8 (ADR-014); language servers and command-line checks per domain (ADR-015); automation flows |
| 6 | RPT-006 Additional references | shadcn/ui skill and MCP server; references and prompts (ADR-016) |
| 7 | RPT-007 Models, RPT-008 Alternative platforms, RPT-009 Documentation tools | Models layer (ADR-006); five target platforms kept, alternatives recorded (Qwen Code selective); Emdash Classic and Orca; documentation tools |
| 7 | RPT-010 New sources, RPT-011 Audit, RPT-012 Operational architecture, RPT-013 Coverage closure | Decisions and proposals in section 0 |

Result: 160 adopted or selective resources, each with a documented compatibility value on every target platform; none is tested yet (T-104).

## 2. Conflicts and When to Use Each

Components that serve the same function. All stay adopted; the guidance below goes into the project instruction template of the agent-based development flow (`docs/project/automation-flows.md`).

| Function | Components | When to use each |
|----------|------------|------------------|
| Planning and decisions | [WKF-001](../../sources/workflows/WKF-001-spec-driven-workflow.md), [AGT-010](../../sources/agents/AGT-010-planner.md), [MET-004](../../sources/methodologies/MET-004-openspec.md), [SKL-052](../../sources/skills/SKL-052-council-review.md), [MOD-002](../../sources/mods/MOD-002-plannotator.md) | Superpowers' writing-plans (WKF-001) plans every task. AGT-010 Planner only when a plan spans several modules and needs a separate agent. OpenSpec only in projects that keep living specifications. Council Review for decisions with stakes (`--quick` for routine ones). Plannotator to annotate and approve a plan before execution. |
| Minimal code | [SKL-001](../../sources/skills/SKL-001-karpathy-skills.md), [MOD-020](../../sources/mods/MOD-020-ponytail.md) | One per session: Karpathy guidelines (SKL-001) by default; Ponytail (MOD-020) when the maintainer wants the stricter, per-turn ruleset. Never both (RPT-004 review). |
| Code review | [AGT-011](../../sources/agents/AGT-011-code-reviewer.md), [AGT-013](../../sources/agents/AGT-013-python-reviewer.md), [AGT-020](../../sources/agents/AGT-020-typescript-reviewer.md), [AGT-022](../../sources/agents/AGT-022-rag-pipeline-reviewer.md), [SKL-021](../../sources/skills/SKL-021-differential-review.md) | AGT-011 for general review; the language reviewer when the change is Python (AGT-013) or TypeScript (AGT-020); AGT-022 for RAG pipelines; SKL-021 when the review is about security impact of a diff. |
| Tests | [AGT-012](../../sources/agents/AGT-012-tdd-guide.md), [SKL-010](../../sources/skills/SKL-010-python-testing.md), [SKL-017](../../sources/skills/SKL-017-webapp-testing.md) | Superpowers' test-driven-development drives the loop; AGT-012 when a separate agent is wanted; SKL-010 for Python test patterns; SKL-017 for browser tests of web apps. |
| Security | [AGT-014](../../sources/agents/AGT-014-security-reviewer.md), [SKL-018](../../sources/skills/SKL-018-security-review.md), [SKL-019](../../sources/skills/SKL-019-security-threat-model.md), [SKL-020](../../sources/skills/SKL-020-semgrep.md), [MCP-019](../../sources/mcps/MCP-019-semgrep.md), [PLG-017](../../sources/plugins/PLG-017-security-guidance.md), [UTL-016](../../sources/utilities/UTL-016-gitleaks.md), [UTL-006](../../sources/utilities/UTL-006-skillspector.md), [MOD-001](../../sources/mods/MOD-001-cc-safety-net.md), [MOD-005](../../sources/mods/MOD-005-blast-radius.md), [MOD-013](../../sources/mods/MOD-013-secret-guard.md), [MOD-014](../../sources/mods/MOD-014-recording-mode.md) | Before installing a skill or plugin: SkillSpector (UTL-006). Before a commit: Gitleaks (UTL-016). Design: SKL-019 threat model. Code: SKL-018 or AGT-014, with Semgrep (SKL-020 or MCP-019, same engine: the skill for a one-off scan, the server for repeated queries). PLG-017 warns while editing on Claude Code. Guards on Claude Code: MOD-001 for destructive commands, MOD-005 for impact before an edit, MOD-013 for secrets, MOD-014 only while recording. |
| UI quality | [SKL-013](../../sources/skills/SKL-013-frontend-design.md), [SKL-037](../../sources/skills/SKL-037-impeccable.md), [SKL-014](../../sources/skills/SKL-014-web-design-guidelines.md), [SKL-038](../../sources/skills/SKL-038-baseline-ui.md), [SKL-041](../../sources/skills/SKL-041-improve-ui.md), [SKL-047](../../sources/skills/SKL-047-anti-ui-slop.md), [SKL-054](../../sources/skills/SKL-054-shadcn.md), [AGT-017](../../sources/agents/AGT-017-ui-ux-designer.md) | New interfaces: Impeccable (SKL-037), with SKL-013 kept as Anthropic's base at the maintainer's request; shadcn/ui projects add SKL-054. Quick fix of generic UI: SKL-038. Audit and plan on an existing product: SKL-041. Review of AI-looking UI (decided 2026-12-06): SKL-069 unslop on web projects, SKL-064 unslop-anything on web and mobile (local scan). Finish gate before shipping: SKL-047. Guideline check: SKL-014. Design work as a separate agent: AGT-017. |
| Accessibility | [SKL-015](../../sources/skills/SKL-015-accessibility.md), [SKL-042](../../sources/skills/SKL-042-fixing-accessibility.md), [AGT-018](../../sources/agents/AGT-018-accessibility-expert.md) | SKL-042 to fix HTML accessibility in code; SKL-015 for the ECC checklist during reviews; AGT-018 for a full audit. |
| Motion | [SKL-043](../../sources/skills/SKL-043-animate.md), [SKL-045](../../sources/skills/SKL-045-review-animations.md), [SKL-039](../../sources/skills/SKL-039-fixing-motion-performance.md), [SKL-044](../../sources/skills/SKL-044-animation-performance.md), [SKL-046](../../sources/skills/SKL-046-fix-layout-shift.md) | SKL-043 to build an animation; SKL-045 to review it; SKL-039 or SKL-044 for performance (same subject, different authors: SKL-044 when the frame budget is the question, SKL-039 for layout thrashing and blur); SKL-046 for layout shifts. |
| Browser | [MCP-005](../../sources/mcps/MCP-005-playwright.md), [MCP-014](../../sources/mcps/MCP-014-chrome-devtools.md), [SKL-017](../../sources/skills/SKL-017-webapp-testing.md), [MCP-030](../../sources/mcps/MCP-030-obscura.md) (added 2026-12-07) | Playwright (MCP-005) to drive and test pages; Chrome DevTools (MCP-014) to inspect performance, network and console; SKL-017 for written browser tests. Obscura (MCP-030, added 2026-12-07) for light page reading by agents, especially on a light laptop; standard build without stealth. |
| Session and usage views | [MOD-004](../../sources/mods/MOD-004-token-weather.md), [MOD-018](../../sources/mods/MOD-018-usage-meter.md), [MOD-007](../../sources/mods/MOD-007-flightdeck.md), [MOD-017](../../sources/mods/MOD-017-mission-control.md), [MOD-016](../../sources/mods/MOD-016-goal-meter.md), [PLG-020](../../sources/plugins/PLG-020-session-report.md), [MOD-010](../../sources/mods/MOD-010-opencode-quota.md), [MOD-003](../../sources/mods/MOD-003-agent-notifications.md) | On Claude Code pick one usage view: MOD-018 for plan limits or MOD-004 for the context window; one agent view: MOD-017 (live map) or MOD-007; MOD-016 only with `/goal`; PLG-020 for a report after the session. On OpenCode: MOD-010. MOD-003 notifications on both. |
| Documentation lookup | [MCP-006](../../sources/mcps/MCP-006-context7.md), [MCP-027](../../sources/mcps/MCP-027-openai-docs-mcp.md), [SKL-055](../../sources/skills/SKL-055-openai-docs.md) | Context7 for library documentation; the OpenAI Docs MCP with its skill only for OpenAI and Codex questions. |
| Writing and documentation | [SKL-056](../../sources/skills/SKL-056-docs-governance.md), [SKL-057](../../sources/skills/SKL-057-living-docs-governance.md), [SKL-058](../../sources/skills/SKL-058-elements-of-style.md), [SKL-059](../../sources/skills/SKL-059-avoid-ai-writing.md), [SKL-060](../../sources/skills/SKL-060-architecture-decision-records.md), [SKL-061](../../sources/skills/SKL-061-changelog-automation.md), [AGT-029](../../sources/agents/AGT-029-docs-architect.md), [AGT-030](../../sources/agents/AGT-030-mermaid-expert.md), [AGT-031](../../sources/agents/AGT-031-doc-updater.md), [PLG-019](../../sources/plugins/PLG-019-claude-md-management.md) | Organize with SKL-057 (roles) and audit with SKL-056; write with SKL-058 and clean with SKL-059; ADRs with SKL-060 and the repository template; changelogs with SKL-061; long manuals with AGT-029; diagrams with AGT-030; AGT-031 only on request; PLG-019 for CLAUDE.md files. |
| Git and files | [MCP-013](../../sources/mcps/MCP-013-git.md), [MCP-007](../../sources/mcps/MCP-007-github.md), [MCP-012](../../sources/mcps/MCP-012-filesystem.md) | Local history: Git MCP (MCP-013); GitHub issues and pull requests: GitHub MCP (MCP-007); MCP-012 only where the platform's own file tools are not available. Commits still need the maintainer's approval. |
| Development environments | [UTL-022](../../sources/utilities/UTL-022-emdash.md), [UTL-023](../../sources/utilities/UTL-023-orca.md), [UTL-024](../../sources/utilities/UTL-024-claude-squad.md) | Emdash Classic (UTL-022) as the default desktop environment; Orca (UTL-023) when Gemini CLI or remote worktrees are needed; Claude Squad (UTL-024) on a light laptop. |
| Memory (decided 2026-12-06) | MCP-028 Engram; repository Markdown; PLG-002 claude-mem, MCP-002, MCP-010, MCP-029 Basic Memory (reference); Obsidian postponed | Repository Markdown for project truth, Engram for session memory (local mode); the references only if Engram fails a platform test |
| Code understanding (decided 2026-12-06) | SKL-068 Understand Anything; PLG-025 Floorplan (reference); AGT-030 | SKL-068 in the `base` profile, on demand, area-level first; AGT-030 for single diagrams |
| Dynamic security and dependencies (decided 2026-12-06) | UTL-031 ZAP, UTL-032 Nuclei, UTL-033 Darkmoon (reference); UTL-034 OSV-Scanner, UTL-035 pip-audit, `npm audit` | ZAP Baseline on the local app before a release; Nuclei by hand as complement; OSV-Scanner in every project; pip-audit or `npm audit` when the language needs `--fix` or an SBOM |
| Subagents (added 2026-12-07) | SAG-001 to SAG-028 (RPT-014, ADR-019); AGT-041 to AGT-043 | Superpowers workflow subagents in lane L; read-only explorers and reviewers for single tasks; when to delegate: usage guide §6a; model tier per file (ADR-020). Not counted in §3, which keeps the state at version 0.8.0. |
| Similar names | PLG-022 AgentReach (`bojieli`, adopted) and PLG-023 Agent-Reach (`Panniantong`, reference) | Different projects; only PLG-022 is in the ecosystem |
| Models | [UTL-018](../../sources/utilities/UTL-018-ollama.md), [MDL-001](../../sources/models/MDL-001-qwen3-coder-30b-a3b.md), [MDL-002](../../sources/models/MDL-002-gpt-oss-20b.md), [MDL-003](../../sources/models/MDL-003-devstral-small-2.md), [MDL-004](../../sources/models/MDL-004-groq-free-tier.md), [MDL-006](../../sources/models/MDL-006-gemini-api-free-tier.md), [MDL-005](../../sources/models/MDL-005-openrouter-free.md) | a GPU workstation local: MDL-001 first (fastest MoE), MDL-002 for tool-heavy work, MDL-003 when quality matters more than speed. a light laptop or long sessions: MDL-004 Groq; MDL-006 Gemini only for public or personal non-sensitive code (ADR-006); MDL-005 after checking the model's data policy. Revision 2026-12-06: Groq's 8,000 tokens a minute rejects large agent requests, so use it for short tasks; Gemini CLI now needs an API key (the unpaid 250-requests-a-day tier is listed in its documentation but contradicted by Google's announcement; to confirm by test); MDL-008 Nemotron 3 Ultra (trial) for long context on non-sensitive code. Decided on 2026-12-06: one model per platform session (option A) in the first Phase 8 configuration; B and C prepared in RPT-012 §3.3. |

## 3. Definitive Ecosystem per Platform

Adopted and selective resources by compatibility value (documented, not tested); state at the closing of Phase 7 (version 0.8.0), 187 resources:

| Platform | Native | Fully Compatible | Adaptable | Partially Compatible | Platform-Specific | Unsupported |
|----------|------:|------:|------:|------:|------:|------:|
| OpenCode | 7 | 107 | 46 | 1 | 26 | 0 |
| Claude Code | 66 | 109 | 5 | 0 | 7 | 0 |
| Codex CLI | 5 | 108 | 45 | 1 | 28 | 0 |
| Gemini CLI | 5 | 103 | 42 | 1 | 28 | 8 |
| Cursor | 4 | 112 | 35 | 1 | 28 | 7 |

### OpenCode

| Layer | Receives (adapter needed where the resource file says Adaptable) |
|-------|----------|
| Ecosystems | ECO-002, ECO-003 |
| Methodologies | MET-001, MET-002, MET-004 |
| Workflows | WKF-001 |
| Agents | AGT-010, AGT-011, AGT-012, AGT-013, AGT-014, AGT-015, AGT-016, AGT-017, AGT-018, AGT-019, AGT-020, AGT-021, AGT-022, AGT-023, AGT-024, AGT-025, AGT-026, AGT-027, AGT-028, AGT-029, AGT-030, AGT-031, AGT-034, AGT-035, AGT-036, AGT-037, AGT-038, AGT-039, AGT-040 |
| Skills | SKL-001, SKL-009, SKL-010, SKL-011, SKL-012, SKL-013, SKL-014, SKL-015, SKL-016, SKL-017, SKL-018, SKL-019, SKL-020, SKL-021, SKL-022, SKL-023, SKL-024, SKL-025, SKL-026, SKL-027, SKL-028, SKL-029, SKL-030, SKL-031, SKL-032, SKL-033, SKL-034, SKL-035, SKL-036, SKL-037, SKL-038, SKL-039, SKL-040, SKL-041, SKL-042, SKL-043, SKL-044, SKL-045, SKL-046, SKL-047, SKL-052, SKL-054, SKL-055, SKL-056, SKL-057, SKL-058, SKL-059, SKL-060, SKL-061, SKL-064, SKL-065, SKL-066, SKL-067, SKL-068, SKL-069, SKL-072, SKL-073, SKL-074, SKL-075 |
| Mods | MOD-001, MOD-002, MOD-003, MOD-010, MOD-011, MOD-020 |
| Plugins | PLG-021, PLG-022 |
| MCP servers | MCP-004, MCP-005, MCP-006, MCP-007, MCP-012, MCP-013, MCP-014, MCP-015, MCP-016, MCP-017, MCP-018, MCP-019, MCP-020, MCP-021, MCP-022, MCP-026, MCP-027, MCP-028 |
| Language servers | LSP-001, LSP-002, LSP-003, LSP-004, LSP-005, LSP-006 |
| Utilities | UTL-001, UTL-002, UTL-005, UTL-006, UTL-009, UTL-010, UTL-011, UTL-012, UTL-013, UTL-014, UTL-015, UTL-016, UTL-017, UTL-018, UTL-020, UTL-022, UTL-023, UTL-024, UTL-028, UTL-029, UTL-030, UTL-031, UTL-032, UTL-034, UTL-035, UTL-036, UTL-037 |
| Models | MDL-001, MDL-002, MDL-003, MDL-004, MDL-005, MDL-006, MDL-008 |
| Platforms | PLT-001 |

Not available on OpenCode (equivalent or gap in each file): MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-013, MOD-014, MOD-015, MOD-016, MOD-017, MOD-018, MOD-019, PLG-001, PLG-015, PLG-016, PLG-017, PLG-018, PLG-019, PLG-020, PLG-024, PLT-002, PLT-003, PLT-004, PLT-005, PLT-006.

### Claude Code

| Layer | Receives (adapter needed where the resource file says Adaptable) |
|-------|----------|
| Ecosystems | ECO-002, ECO-003 |
| Methodologies | MET-001, MET-002, MET-004 |
| Workflows | WKF-001 |
| Agents | AGT-010, AGT-011, AGT-012, AGT-013, AGT-014, AGT-015, AGT-016, AGT-017, AGT-018, AGT-019, AGT-020, AGT-021, AGT-022, AGT-023, AGT-024, AGT-025, AGT-026, AGT-027, AGT-028, AGT-029, AGT-030, AGT-031, AGT-034, AGT-035, AGT-036, AGT-037, AGT-038, AGT-039, AGT-040 |
| Skills | SKL-001, SKL-009, SKL-010, SKL-011, SKL-012, SKL-013, SKL-014, SKL-015, SKL-016, SKL-017, SKL-018, SKL-019, SKL-020, SKL-021, SKL-022, SKL-023, SKL-024, SKL-025, SKL-026, SKL-027, SKL-028, SKL-029, SKL-030, SKL-031, SKL-032, SKL-033, SKL-034, SKL-035, SKL-036, SKL-037, SKL-038, SKL-039, SKL-040, SKL-041, SKL-042, SKL-043, SKL-044, SKL-045, SKL-046, SKL-047, SKL-052, SKL-054, SKL-055, SKL-056, SKL-057, SKL-058, SKL-059, SKL-060, SKL-061, SKL-064, SKL-065, SKL-066, SKL-067, SKL-068, SKL-069, SKL-072, SKL-073, SKL-074, SKL-075 |
| Mods | MOD-001, MOD-002, MOD-003, MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-013, MOD-014, MOD-015, MOD-016, MOD-017, MOD-018, MOD-019, MOD-020 |
| Plugins | PLG-001, PLG-015, PLG-016, PLG-017, PLG-018, PLG-019, PLG-020, PLG-021, PLG-022, PLG-024 |
| MCP servers | MCP-004, MCP-005, MCP-006, MCP-007, MCP-012, MCP-013, MCP-014, MCP-015, MCP-016, MCP-017, MCP-018, MCP-019, MCP-020, MCP-021, MCP-022, MCP-026, MCP-027, MCP-028 |
| Language servers | LSP-001, LSP-002, LSP-003, LSP-004, LSP-005, LSP-006 |
| Utilities | UTL-001, UTL-002, UTL-005, UTL-006, UTL-009, UTL-010, UTL-011, UTL-012, UTL-013, UTL-014, UTL-015, UTL-016, UTL-017, UTL-018, UTL-020, UTL-022, UTL-023, UTL-024, UTL-028, UTL-029, UTL-030, UTL-031, UTL-032, UTL-034, UTL-035, UTL-036, UTL-037 |
| Models | MDL-001, MDL-002, MDL-003, MDL-004, MDL-005, MDL-006, MDL-008 |
| Platforms | PLT-002 |

Not available on Claude Code (equivalent or gap in each file): MOD-010, MOD-011, PLT-001, PLT-003, PLT-004, PLT-005, PLT-006.

### Codex CLI

| Layer | Receives (adapter needed where the resource file says Adaptable) |
|-------|----------|
| Ecosystems | ECO-002, ECO-003 |
| Methodologies | MET-001, MET-002, MET-004 |
| Workflows | WKF-001 |
| Agents | AGT-010, AGT-011, AGT-012, AGT-013, AGT-014, AGT-015, AGT-016, AGT-017, AGT-018, AGT-019, AGT-020, AGT-021, AGT-022, AGT-023, AGT-024, AGT-025, AGT-026, AGT-027, AGT-028, AGT-029, AGT-030, AGT-031, AGT-034, AGT-035, AGT-036, AGT-037, AGT-038, AGT-039, AGT-040 |
| Skills | SKL-001, SKL-009, SKL-010, SKL-011, SKL-012, SKL-013, SKL-014, SKL-015, SKL-016, SKL-017, SKL-018, SKL-019, SKL-020, SKL-021, SKL-022, SKL-023, SKL-024, SKL-025, SKL-026, SKL-027, SKL-028, SKL-029, SKL-030, SKL-031, SKL-032, SKL-033, SKL-034, SKL-035, SKL-036, SKL-037, SKL-038, SKL-039, SKL-040, SKL-041, SKL-042, SKL-043, SKL-044, SKL-045, SKL-046, SKL-047, SKL-052, SKL-054, SKL-055, SKL-056, SKL-057, SKL-058, SKL-059, SKL-060, SKL-061, SKL-064, SKL-065, SKL-066, SKL-067, SKL-068, SKL-069, SKL-072, SKL-073, SKL-074, SKL-075 |
| Mods | MOD-001, MOD-002, MOD-003, MOD-020 |
| Plugins | PLG-021, PLG-022 |
| MCP servers | MCP-004, MCP-005, MCP-006, MCP-007, MCP-012, MCP-013, MCP-014, MCP-015, MCP-016, MCP-017, MCP-018, MCP-019, MCP-020, MCP-021, MCP-022, MCP-026, MCP-027, MCP-028 |
| Language servers | LSP-001, LSP-002, LSP-003, LSP-004, LSP-005, LSP-006 |
| Utilities | UTL-001, UTL-002, UTL-005, UTL-006, UTL-009, UTL-010, UTL-011, UTL-012, UTL-013, UTL-014, UTL-015, UTL-016, UTL-017, UTL-018, UTL-020, UTL-022, UTL-023, UTL-024, UTL-028, UTL-029, UTL-030, UTL-031, UTL-032, UTL-034, UTL-035, UTL-036, UTL-037 |
| Models | MDL-001, MDL-002, MDL-003, MDL-004, MDL-005, MDL-006, MDL-008 |
| Platforms | PLT-003 |

Not available on Codex CLI (equivalent or gap in each file): MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-010, MOD-011, MOD-013, MOD-014, MOD-015, MOD-016, MOD-017, MOD-018, MOD-019, PLG-001, PLG-015, PLG-016, PLG-017, PLG-018, PLG-019, PLG-020, PLG-024, PLT-001, PLT-002, PLT-004, PLT-005, PLT-006.

### Gemini CLI

| Layer | Receives (adapter needed where the resource file says Adaptable) |
|-------|----------|
| Ecosystems | ECO-002, ECO-003 |
| Methodologies | MET-001, MET-002, MET-004 |
| Workflows | WKF-001 |
| Agents | AGT-010, AGT-011, AGT-012, AGT-013, AGT-014, AGT-015, AGT-016, AGT-017, AGT-018, AGT-019, AGT-020, AGT-021, AGT-022, AGT-023, AGT-024, AGT-025, AGT-026, AGT-027, AGT-028, AGT-029, AGT-030, AGT-031, AGT-034, AGT-035, AGT-036, AGT-037, AGT-038, AGT-039, AGT-040 |
| Skills | SKL-001, SKL-009, SKL-010, SKL-011, SKL-012, SKL-013, SKL-014, SKL-015, SKL-016, SKL-017, SKL-018, SKL-019, SKL-020, SKL-021, SKL-022, SKL-023, SKL-024, SKL-025, SKL-026, SKL-027, SKL-028, SKL-029, SKL-030, SKL-031, SKL-032, SKL-033, SKL-034, SKL-035, SKL-036, SKL-037, SKL-038, SKL-039, SKL-040, SKL-041, SKL-042, SKL-043, SKL-044, SKL-045, SKL-046, SKL-047, SKL-052, SKL-054, SKL-055, SKL-056, SKL-057, SKL-058, SKL-059, SKL-060, SKL-061, SKL-064, SKL-065, SKL-066, SKL-067, SKL-068, SKL-069, SKL-072, SKL-073, SKL-074, SKL-075 |
| Mods | MOD-001, MOD-002, MOD-003, MOD-020 |
| Plugins | PLG-021, PLG-022 |
| MCP servers | MCP-004, MCP-005, MCP-006, MCP-007, MCP-012, MCP-013, MCP-014, MCP-015, MCP-016, MCP-017, MCP-018, MCP-019, MCP-020, MCP-021, MCP-022, MCP-026, MCP-027, MCP-028 |
| Language servers | LSP-001, LSP-002, LSP-003, LSP-004, LSP-005, LSP-006 |
| Utilities | UTL-001, UTL-002, UTL-005, UTL-006, UTL-009, UTL-010, UTL-011, UTL-012, UTL-013, UTL-014, UTL-015, UTL-016, UTL-017, UTL-020, UTL-023, UTL-024, UTL-028, UTL-029, UTL-030, UTL-031, UTL-032, UTL-034, UTL-035, UTL-036, UTL-037 |
| Models | MDL-006 |
| Platforms | PLT-004 |

Not available on Gemini CLI (equivalent or gap in each file): MDL-001, MDL-002, MDL-003, MDL-004, MDL-005, MDL-008, MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-010, MOD-011, MOD-013, MOD-014, MOD-015, MOD-016, MOD-017, MOD-018, MOD-019, PLG-001, PLG-015, PLG-016, PLG-017, PLG-018, PLG-019, PLG-020, PLG-024, PLT-001, PLT-002, PLT-003, PLT-005, PLT-006, UTL-018, UTL-022.

### Cursor

| Layer | Receives (adapter needed where the resource file says Adaptable) |
|-------|----------|
| Ecosystems | ECO-002, ECO-003 |
| Methodologies | MET-001, MET-002, MET-004 |
| Workflows | WKF-001 |
| Agents | AGT-010, AGT-011, AGT-012, AGT-013, AGT-014, AGT-015, AGT-016, AGT-017, AGT-018, AGT-019, AGT-020, AGT-021, AGT-022, AGT-023, AGT-024, AGT-025, AGT-026, AGT-027, AGT-028, AGT-029, AGT-030, AGT-031, AGT-034, AGT-035, AGT-036, AGT-037, AGT-038, AGT-039, AGT-040 |
| Skills | SKL-001, SKL-009, SKL-010, SKL-011, SKL-012, SKL-013, SKL-014, SKL-015, SKL-016, SKL-017, SKL-018, SKL-019, SKL-020, SKL-021, SKL-022, SKL-023, SKL-024, SKL-025, SKL-026, SKL-027, SKL-028, SKL-029, SKL-030, SKL-031, SKL-032, SKL-033, SKL-034, SKL-035, SKL-036, SKL-037, SKL-038, SKL-039, SKL-040, SKL-041, SKL-042, SKL-043, SKL-044, SKL-045, SKL-046, SKL-047, SKL-052, SKL-054, SKL-055, SKL-056, SKL-057, SKL-058, SKL-059, SKL-060, SKL-061, SKL-064, SKL-065, SKL-066, SKL-067, SKL-068, SKL-069, SKL-072, SKL-073, SKL-074, SKL-075 |
| Mods | MOD-001, MOD-002, MOD-003, MOD-020 |
| Plugins | PLG-021, PLG-022 |
| MCP servers | MCP-004, MCP-005, MCP-006, MCP-007, MCP-012, MCP-013, MCP-014, MCP-015, MCP-016, MCP-017, MCP-018, MCP-019, MCP-020, MCP-021, MCP-022, MCP-026, MCP-027, MCP-028 |
| Language servers | LSP-001, LSP-002, LSP-003, LSP-004, LSP-005, LSP-006 |
| Utilities | UTL-001, UTL-002, UTL-005, UTL-006, UTL-009, UTL-010, UTL-011, UTL-012, UTL-013, UTL-014, UTL-015, UTL-016, UTL-017, UTL-020, UTL-022, UTL-023, UTL-024, UTL-028, UTL-029, UTL-030, UTL-031, UTL-032, UTL-034, UTL-035, UTL-036, UTL-037 |
| Models | MDL-008 |
| Platforms | PLT-005 |

Not available on Cursor (equivalent or gap in each file): MDL-001, MDL-002, MDL-003, MDL-004, MDL-005, MDL-006, MOD-004, MOD-005, MOD-006, MOD-007, MOD-008, MOD-009, MOD-010, MOD-011, MOD-013, MOD-014, MOD-015, MOD-016, MOD-017, MOD-018, MOD-019, PLG-001, PLG-015, PLG-016, PLG-017, PLG-018, PLG-019, PLG-020, PLG-024, PLT-001, PLT-002, PLT-003, PLT-004, PLT-006, UTL-018.

## 4. Setup Order for Phase 8

1. Platform base: OpenCode 2 with the configuration of ADR-012 and ADR-015; Claude Code; then Codex CLI and Cursor; Gemini CLI last, with an API key (RPT-013 §4).
2. Methodology: Superpowers (ECO-002), ECC rules (UTL-005), Council Review (SKL-052), Karpathy guidelines (SKL-001).
3. Checks and security: the command-line checks of ADR-015 for the domains in use, Gitleaks, SkillSpector, then the security skills and guards.
4. Domain packs: agents, skills, MCP servers and language servers of each domain, one domain at a time.
5. Documentation tools, mods and development environments.
6. Models: measure a GPU workstation first (GPU memory, `llama-bench`), then Ollama with the Vulkan backend and the measured local model; free tiers on a light laptop.
7. Decided or proposed on 2026-12-06 (RPT-012): one model per platform (option A); Engram on both machines with Git Sync; domain profiles from the definitions in this repository; ZAP and dependency checks for web projects; the usage guide checked step by step.

8. Proposed (RPT-013): the `base` profile tested first by the compatibility protocol; ccusage baseline per workflow; memory routines from the usage guide.

Every step is tested on a test machine before it is automated (ADR-007).

## 4.1 Privacy and Telemetry Settings Collected by the Research

| Resource | Setting |
|----------|---------|
| MET-004 OpenSpec | `OPENSPEC_TELEMETRY=0` |
| UTL-022 Emdash Classic | `TELEMETRY_ENABLED=false` |
| UTL-023 Orca | Usage data off; bots off unless needed |
| PLT-006 Qwen Code | Authentication on its daemon before use |
| PLT-008 Mistral Vibe (reference) | `enable_telemetry = false` |
| UTL-001 MarkItDown | Without the Azure and YouTube extras |
| MDL-006 Gemini API, MDL-005 OpenRouter | Privacy rule of ADR-006 |
| UTL-006 SkillSpector | `--no-llm` unless the LLM stage is approved |
| UTL-030 skills CLI (decided) | `DISABLE_TELEMETRY=1` |
| MCP-028 Engram (decided) | Local mode; cloud off |
| MDL-008 Nemotron 3 Ultra (decided) | Privacy rule of ADR-006 (trial terms, logged use) |
| SKL-064 unslop-anything (decided) | Do not run the `research/` scripts (network) |
| UTL-032 Nuclei (decided) | Cloud tier off; template updates only when the maintainer runs them |
| UTL-034 OSV-Scanner (decided) | `--offline` for private repositories |
| UTL-031 ZAP (decided) | Only against the maintainer's own apps; reports kept private |
| UTL-036 MLflow | `MLFLOW_DISABLE_TELEMETRY=true` |
| UTL-037 ccusage | `--offline`, `DO_NOT_TRACK=1` |

## 5. Open Items for Phase 8

- T-104: every compatibility value is documented, not tested.
- T-126: community data (authors, stars) not measured for Phases 4 to 7.
- T-89: re-verify the workstation inventory on the test machines.
- The maintainer's own OpenCode agents (AGT-005 to AGT-007): keep, rewrite or retire during T-127. Engram: adopted as MCP-028 (decided 2026-12-06).
- Polaris (RX 400/500) memory size and local model speed: unknown until measured.
- PLT-004 Gemini CLI: API-key access to be confirmed by test (RPT-013 §4).
- Compatibility tests by the protocol (`docs/setup/compatibility-testing.md`); memory and token rules measured (RPT-013).
- The models update flow and the stale-file check (ADR-006).
- ZAP practical coverage on the maintainer's own apps (UTL-031).
- Profile definitions and templates layout in this repository (T-125, ADR-017).
- Possible repository renames (RPT-012 §6.3), after Phase 7.
