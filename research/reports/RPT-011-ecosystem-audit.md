# RPT-011 — Ecosystem Audit (Coverage, Redundancy, Tokens and Free Use)

**Phase 7, Iteration 5 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** full audit requested by the maintainer on 2026-12-06 before closing Phase 7: coverage of the ten domains (ADR-009) across every layer, redundancy and risk, token and context optimization per platform, and viability without paid subscriptions.
**Research date:** 2026-12-06
**Status:** accepted on 2026-12-06 (review: `docs/reviews/RPT-011-architecture-review.md`), revision 3: every partial item of §2.1 and §2.2 has a closure in RPT-013 (summary in §9). Revision 2 (2026-12-06): updated with the maintainer's decisions of 2026-12-06 (security tools, dependency scanning, models, memory). Proposals only; no resource changes.

---

## 1. Method and Data

- Resource data: YAML front matter, *Category* row and *Platform Compatibility* table of the 240 files in `sources/` at `a5328bd`; 160 are adopted or selective. Coverage per domain from `domain_coverage` in `docs/status/project-status.json` and ADR-015.
- Platform features, quotas and terms: official documentation read on 2026-12-06 (sources in §8). Where only third-party pages carried a figure, it is marked.
- Hardware as recorded in ADR-006: a GPU workstation (about 32 GB RAM and an AMD Polaris-class GPU, RX 400/500 series, without ROCm support) and a light laptop (about 12 GB RAM, integrated graphics). **The GPU memory size is unknown** (Polaris cards ship with 4 GB or 8 GB); nothing was measured.
- Every compatibility value is documented, not tested (T-104). "Covered" below means *selected in the catalog*, never *working*.

## 2. Coverage Matrix

Legend: **C** covered (at least one adopted or selective component), **P** partial (a gap is recorded), **M** missing, **—** not applicable. Layers that are the same for every domain are in §2.2.

### 2.1 Domain-specific layers

| Domain | Agents | Skills | MCP · plugins | LSP | CLI checks (ADR-015) | Security | Verdict |
|--------|:-:|:-:|:-:|:-:|:-:|:-:|---------|
| Backend | C (6) | C (4) | C | C (Pyright) | C | C | **Covered for Python only**; Node, Go or Java backends missing |
| UI/UX design | C (2) | C (11) | C | C | C | — | **Covered, redundant** (§3) |
| Frontend | C (2) | C (7) | C | C (tsc) | C | — | **Covered**; edge-data UI testing missing (SKL-065 proposed) |
| Cybersecurity | P (1) | C (4) | C | — | C | — | **Covered (decided 2026-12-06):** static analysis and secrets (existing), dynamic testing with UTL-031 ZAP (adopted, decided) and UTL-032 Nuclei (selective, decided), dependency scanning with UTL-034 OSV-Scanner, UTL-035 pip-audit and `npm audit` (proposed). Strix rejected, Darkmoon reference. Nothing tested: ZAP's practical coverage is validated in Phase 8 |
| AI engineering | C (2) | P (3) | P (Context7 only) | C | C | — | **Partial:** no tracing or observability of LLM calls; evaluation is one skill |
| Machine learning | P (1) | C (3) | C (Jupyter MCP) | C | C (nbQA) | — | **Partial:** no experiment tracking; local training limited by hardware (§5) |
| Data analysis | C (2) | C (3) | C | C | C | — | **Covered** |
| Data engineering | P (1) | P (2) | C | **M** (no SQL language server) | C (SQLFluff) | — | **Partial** |
| DevOps and infrastructure | P (1) | P (2) | C (4) | C (bash, YAML) | C (4) | — | **Covered, partly oversized** (§3) |
| Mobile | P (1) | P (2) | P (1) | C (Dart, tsc) | C | — | **Thinnest domain**; three skills proposed in RPT-010 |

### 2.2 Cross-cutting layers

| Layer | State | Finding |
|-------|-------|---------|
| Platforms | C | Five targets (PLT-001 to PLT-005); **Gemini CLI's free Google-login path stopped on 2026-06-18** (§5.2): PLT-004 must be re-checked |
| Models | C | Three local, three hosted (MDL-001 to MDL-006); newer local models exist (§5.1); Gemini terms changed (§5.2) |
| Methodologies and workflows | C | Superpowers (ECO-002), WKF-001, MET-001, MET-002, MET-004 |
| Automations | P | Source intake and phase research implemented; agent-based development flow and stale-file check wait for Phase 8 (T-122) |
| Documentation | C | RPT-009 set; checks `markdownlint-cli2` and `vale` |
| Knowledge management and persistent memory | **P — inconsistent** | Engram is in use but **has no resource file**; every memory component in the catalog is reference (PLG-002, MCP-002, MCP-010). MCP-028 Engram adopted by the maintainer on 2026-12-06 (RPT-010; recorded when the patch is approved); Obsidian postponed |
| Context recovery between sessions | **M** | No documented procedure for resuming work after days (RPT-012 §5, workflow 8) |
| Cross-platform compatibility | P | Documented for all 160; tested for none (T-104) |
| Token and cost control | P | Usage views exist for Claude Code (MOD-004, MOD-018) and OpenCode (MOD-010); no per-platform rules (§4) |

### 2.3 Usable resources per platform (documented, not tested)

| Platform | Native | Fully Compatible | Adaptable | Partially | Platform-Specific | Unsupported |
|----------|------:|------:|------:|------:|------:|------:|
| OpenCode | 7 | 88 | 38 | 1 | 26 | 0 |
| Claude Code | 57 | 93 | 3 | 0 | 7 | 0 |
| Codex CLI | 5 | 90 | 36 | 1 | 28 | 0 |
| Gemini CLI | 5 | 85 | 34 | 1 | 28 | 7 |
| Cursor | 4 | 93 | 27 | 1 | 28 | 7 |

Claude Code gets the most native components because most mods and plugins are written for it; OpenCode, Codex and Gemini depend on adapters for about a quarter of the set.

## 3. Redundancy, Size and Risk

### 3.1 Redundant (marked, not removed — maintainer decision of 2026-12-03)

| Function | Components | Finding |
|----------|------------|---------|
| UI quality | 8 (SKL-013, -014, -037, -038, -041, -047, -054, AGT-017) | The RPT-999 rule (one per task stage) is needed; loading all of them wastes context |
| Motion | 5 (SKL-039, -043, -044, -045, -046) | SKL-039 and SKL-044 cover the same subject |
| Session and usage views (Claude Code) | 8 mods and plugins | One usage view and one agent view are enough |
| Semgrep | SKL-020 and MCP-019 | Same engine |
| Planning | WKF-001, AGT-010, MET-004, SKL-052, MOD-002 | Superpowers already plans every task |

### 3.2 Oversized for this context (student, two machines, no cluster)

| Component | Why it is oversized | Simpler alternative |
|-----------|---------------------|---------------------|
| Kubernetes MCP | No cluster on a test machine | Install only when a cluster exists |
| Docker MCP Gateway | Adds a gateway for what `docker` CLI does | `docker` CLI with Hadolint |
| GitHub MCP, Git MCP | Claude Code's documentation recommends CLI tools (`gh`) over MCP servers to avoid tool-definition overhead | `git` and `gh` CLI; keep the MCP servers off by default |
| MCP-012 Filesystem | Every target platform has its own file tools | Only where file tools are missing |
| SKL-052 Council Review | Several model calls per decision | `--quick`, or only for decisions with stakes |
| Full domain packs loaded at once | Ten domains × several skills in context | Per-domain profiles (RPT-012 §2) |

### 3.3 Risky dependencies

| Risk | Components |
|------|------------|
| Install by `curl … \| bash` | Strix (rejected on 2026-12-06), several installers named in guides: prefer package managers (`pipx`, `npm`, `go install`) |
| Telemetry on by default | skills CLI (UTL-030 proposed), OpenSpec, Emdash Classic, Orca — settings in RPT-999 §4.1 |
| Network from skills or scripts | unslop-anything `research/`, Understand Anything Figma skill, Scrapling (selective), Agent-Reach (reference) |
| Providers that may train on prompts | Gemini API unpaid, Mistral Experiment, NVIDIA trial, some OpenCode Zen free models (§5.2) — ADR-006 privacy rule |
| Non-open licenses | Oh My OpenAgent (SUL-1.0, reference); Obsidian app (proprietary, free) |

### 3.4 Status inconsistencies found

1. **Engram** in use but not catalogued (above).
2. ~~`domain_coverage` lists "AgentReach" under DevOps although it is only a reference~~ — **withdrawn on re-check (2026-12-06):** the matrix names PLG-022 AgentReach (`bojieli/agentreach`, adopted on 2026-12-03), not PLG-023 Agent-Reach (`Panniantong/Agent-Reach`, reference). The status file is correct; the error was this audit's. No change to `project-status.json`; the two similar names are now disambiguated in RPT-999.
3. **MDL-006** says unpaid Gemini prompts may be used for training "outside the EEA, Switzerland and the UK"; the current terms (effective 2026-03-23) say unpaid content is used to improve Google products and may be read by human reviewers, without that regional limit. The practical rule for Colombia does not change.
4. **MDL-004** states that Groq does not train on free-tier data from third-party tables; no official statement was found on 2026-12-06. Mark as unverified.
5. **SKL-001** license: declared, no file (RPT-010).

## 4. Token and Context Optimization per Platform

Facts from each platform's documentation. Savings are **not quantified**: studies of context compression report that removing tokens does not reliably reduce latency or billed cost, and that the same policy helps some tasks and hurts others (arXiv 2607.12161, 2609.32961). Each technique is to be measured on a test machine before it becomes a rule.

| Platform | Techniques that apply | Drawbacks |
|----------|-----------------------|-----------|
| Claude Code | `/context` to see what fills the window; `/clear` between tasks; `/compact`; skills load on demand, so procedures go into skills instead of `CLAUDE.md`; MCP tool definitions are deferred by default (tool search), unused servers turned off with `/mcp`; CLI tools instead of MCP servers; subagents for noisy work (logs, searches); `/usage` attributes plan usage to skills, subagents, plugins and MCP servers; Haiku for subagents (`CLAUDE_CODE_SUBAGENT_MODEL`); advisor tool (experimental) | Compaction loses detail; changing model or tools mid-session invalidates the prompt cache; advisor calls add tokens |
| OpenCode 2 | Per-agent model (`provider/model#variant`); per-agent permissions, including denying a server's tools; built-in Explore and Scout subagents keep searches out of the main context; built-in Compaction agent; cheap model for planning, stronger for building | Per-agent configuration to maintain; free models differ in tool-calling quality |
| Codex CLI | `AGENTS.md` capped by `project_doc_max_bytes` (default 32 KiB); `model_auto_compact_token_limit`; `compact_prompt`; profile files (`~/.codex/<name>.config.toml`, Codex 0.134+) for cheaper or deeper models per task | Profiles are experimental and not supported in the IDE extension |
| Gemini CLI | Every `GEMINI.md` found is concatenated into every prompt, so keep them short; just-in-time context files load per directory; `/compress`; `chatCompression` setting; `/extensions disable`; `/mcp` to list tools; `.geminiignore` | `/compress` replaces history with a summary |
| Cursor | Rule types: Always Apply, Apply Intelligently, Apply to Specific Files (globs), Apply Manually; keep rules under 500 lines and reference files instead of copying them; reads `AGENTS.md` and `CLAUDE.md` | Always-applied rules cost tokens in every chat |

Rules that hold on every platform: one shared, short instruction file (`AGENTS.md`) with platform files pointing to it; domain procedures as skills; MCP servers off unless the task needs them; a fresh session per task; persistent facts in memory (Engram) instead of long histories.

## 5. Viability Without Paid Subscriptions

### 5.1 Local models (A)

| Machine | What fits | Finding |
|---------|-----------|---------|
| GPU workstation | MoE models of about 30B total and 3B active at Q4 (about 18–23 GB) in system RAM; small models (7–9B) fully in the GPU **if** the card has 8 GB | ROCm does not cover Polaris cards; Vulkan does (llama.cpp, Ollama). A 30B-A3B model at Q4_K_M needs about 18.6 GB, more than an 8 GB card: it runs split between GPU and CPU or on CPU only. **Speed is unknown until measured**; measure with `llama-bench -m <model>.gguf` on a GPU workstation. Check the card's memory with `vulkaninfo --summary` or `/sys/class/drm/card*/device/mem_info_vram_total` |
| Light laptop | Only small completion models | Use hosted tiers |

Models released since RPT-007 that fit a GPU workstation's RAM, to be checked by the models update flow (not adopted here): Qwen3.6-35B-A3B (Apache-2.0, about 23 GB in Ollama, 73.4 on SWE-bench Verified by Qwen's own report), Cohere North Mini Code 1.0 (30B-A3B, Apache-2.0, 67.6 by Cohere), Nemotron 3.5 Lightning (30B-A3B, OpenMDW-1.1, about 25 GB). Vendor figures use different harnesses and are not a ranking. Tool calling: Qwen3-Coder and gpt-oss support it; long agent sessions on CPU are slow because every turn re-reads the context.

### 5.2 Free hosted APIs (B), checked 2026-12-06

| Provider | Free offer | Limits | Data use | Truly free? |
|----------|-----------|--------|----------|-------------|
| Groq | Free plan, no card | Per model and organization; for gpt-oss-120b 30 requests/min, 1,000/day, **8,000 tokens/min**, 200,000 tokens/day (figures read from Groq's page by third parties; Groq's page lists them per model) | Not verified officially | Yes. **8,000 tokens per minute rejects a single request larger than that** — too small for agent harnesses with large system prompts |
| OpenRouter `:free` | Free model variants | 20 requests/min; 50/day under 10 credits ever purchased, 1,000/day at 10 or more; failed attempts count | Varies by model | Yes (50/day is a test allowance) |
| Gemini API (unpaid) | AI Studio key | Per project in AI Studio; Gemini CLI with an unpaid key: 250 requests/day, 10/min, Flash only | Unpaid content is used to improve Google products; human reviewers may read it | Yes, with the privacy cost |
| Gemini CLI (Google login) | — | **Stopped serving free, AI Pro and Ultra individual accounts on 2026-06-18** (Google FAQ); Google points individuals to Antigravity CLI | — | No longer |
| Mistral (Experiment plan) | Free plan, phone verification | Shown in the console | Requests may be used for training (official help); an opt-out is reported by third parties | Yes, with the privacy cost |
| NVIDIA build.nvidia.com | Free endpoint (Nemotron 3 Ultra and others) | Not published | Trial terms; free-route use logged and used to improve NVIDIA products | **Trial** |
| OpenCode Zen | Several free models (DeepSeek V4 Flash Free, North Mini Code Free, Nemotron 3 Ultra Free, others) | Not published | Zero retention except models named as collecting data during their free period | Yes, while listed |
| Cerebras | Trial credit (RPT-007, not re-checked) | — | — | Trial |

### 5.3 Scenarios

| Scenario | Works | Main limit |
|----------|-------|------------|
| 1. Paid subscription (Claude or ChatGPT plan) | Everything in the catalog; Claude Code with advisor; Codex | Plan limits; cost |
| 2. Free only (hosted) | OpenCode with Zen free models or OpenRouter; Gemini CLI with an unpaid key (250 requests/day); Codex or OpenCode with Groq for short tasks | Daily caps, 8K tokens/min on Groq, privacy rule excludes educational and partner repositories from training providers |
| 3. Local plus free | OpenCode or Codex with Ollama on a GPU workstation for private code; hosted free tiers for public code and a light laptop | Local speed unmeasured; a light laptop has no useful local model |
| 4. Quota exhausted mid-task | Fallback chain per platform (RPT-012 §3); Engram keeps the state | Switching model loses the cache and part of the reasoning thread |
| 5. Heavy reasoning or very long context | Paid frontier model; free: Nemotron 3 Ultra (trial, 1M context) or Gemini unpaid for public code only | Free options carry privacy and stability costs |

### 5.4 Frank diagnosis

- The catalog is **wide but untested**: 160 selected components, zero tested. Phase 8 must install fewer, per domain, and test before adding.
- **Free-only professional work is possible only for small tasks and public code.** For private or partner code without paying, a GPU workstation with a local MoE model is the only private path, and its speed is unknown until measured.
- **Gemini CLI is no longer the free platform it was** when it was selected; PLT-004 and RPT-999's model guidance must be updated.
- Memory and context recovery are the real missing layer, not more skills.

## 6. Recommendations for the Consolidation

1. Record MCP-028 Engram (decided 2026-12-06) and the context-recovery procedure (RPT-012).
2. Re-check PLT-004 Gemini CLI against the 2026-06-18 change; record Antigravity CLI as a research item, not a target.
3. Fix the status inconsistencies of §3.4 that hold (1, 3, 4, 5); item 2 was withdrawn.
4. Dependency scanning researched (RPT-010 §3.7): OSV-Scanner for every domain, pip-audit and `npm audit` per language; ZAP and Nuclei as dynamic checks — proposed amendment of ADR-015.
5. Per-domain profiles instead of loading every pack (RPT-012); one model (option A) in the first Phase 8 configuration.
6. Measure a GPU workstation (GPU memory, `llama-bench`) as the first Phase 8 step for models.

## 7. Open Data

- GPU memory size; local speed of every model.
- Groq's training policy from an official statement.
- Mistral and OpenCode Zen exact free limits.

## 8. Sources Consulted

`code.claude.com/docs` (costs, advisor); `opencode.ai/docs/agents`, `v2.opencode.ai/agents.md`, `opencode.ai/docs/zen`; `developers.openai.com/codex/config-advanced`, `config-reference`, `config-sample`; `geminicli.com/docs/cli/gemini-md`, `reference/commands`, `resources/quota-and-pricing`; `developers.google.com/gemini-code-assist/resources/faqs`; `cursor.com/docs/rules`, `cursor.com/help/customization/rules`; `console.groq.com/docs/rate-limits`; `openrouter.ai/docs/api-reference/limits`; `ai.google.dev/terms` (effective 2026-03-23); `help.mistral.ai` (Experiment plan); `build.nvidia.com` model page; arXiv 2607.12161 and 2609.32961; Ollama-library and local-model guides of October–November 2026; llama.cpp Vulkan discussions. All read on 2026-12-06.

## 9. Closure of the Partial Items (RPT-013, 2026-12-06)

At the maintainer's request every partial item gets a closure before Phase 7 closes. Detail and components: RPT-013 §2–3.

| Item | Closure | State after closure |
|------|---------|---------------------|
| Backend (Python only) | Node.js components (AGT-034, SKL-072, SKL-073); other languages out of scope | Covered |
| Cybersecurity (1 agent) | AGT-036; ZAP, Nuclei, OSV-Scanner (decided) | Covered |
| AI engineering (no tracing) | UTL-036 MLflow, SKL-075 | Covered |
| Machine learning (no tracking, 1 agent) | UTL-036 MLflow, AGT-037, AGT-038 | Covered |
| Data engineering (no SQL language server) | LSP-006, SKL-073, SKL-074, AGT-035 | Covered |
| DevOps (1 agent) | AGT-039; IaC and Kubernetes on demand | Covered at the needed scale |
| Mobile (thin) | SKL-064, SKL-066, SKL-067, AGT-040 | Covered |
| Knowledge management and memory | MCP-028 Engram; memory protocol (usage guide §5) | Covered by design; tested in Phase 8 |
| Context recovery | Workflow 8; session routines | Covered by design; tested in Phase 8 |
| Token and cost control | UTL-037 ccusage; budget policy (usage guide §6) | Covered by design; measured in Phase 8 |
| Cross-platform compatibility | Test protocol (`docs/setup/compatibility-testing.md`) | **Partial until tested** (needs installation; optional pilot, RPT-013 §7) |
| Automations | T-122 (Phase 8) | Planned |
| Platforms (Gemini CLI) | Decision in RPT-013 §4 | Covered |
