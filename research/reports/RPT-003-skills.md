# RPT-003 — Skills

**Phase 3 of 7 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** skills (`SKILL.md` packages, Agent Skills format) for the ten development domains of ADR-009.
**Out of scope:** agents (Phase 2), plugins and MCP servers (Phase 4), utilities and methodologies (Phase 5). No resource files are created here; that happens after the architecture review.

**Research date:** 2026-12-02

---

## 1. Method

- Sources: the six registered for Phase 3 (`research/research-roadmap.md`), the official skill repositories of Anthropic, OpenAI and Vercel, a domain search (security, data and ML), and the skills of three sources already reviewed (ECC, wshobson/agents, Superpowers).
- Each repository was cloned and inspected at the commit listed in section 2. Skills were catalogued from their `SKILL.md` front matter: 941 skills in 16 sources (12 cloned in this phase, 4 reused from Phase 2). ECC skills were read from their canonical `skills/` directory; its `docs/ja-JP/` and `docs/zh-CN/` copies are translations.
- Licenses were checked per skill where repositories license each skill separately.
- Candidates per domain were compared on length, procedure, bundled scripts and overlap; the finalists were read in full. Scripts of the finalists were searched for network access, shell execution and dynamic code.
- Superpowers (ADR-001) is the baseline: its 15 skills cover test-driven development, planning, debugging, verification and code review, and are not duplicated.
- Star counts were not measured: the GitHub API was not available from the research environment.

## 2. Inventory

| Source | Commit · date | License | Skills | Commits · author identities | Nature |
|---|---|---|---|---|---|
| multica-ai/andrej-karpathy-skills | `2c60614` · 2026-04-20 | MIT (README) | 1 | 28 · 8 | Behavioral guidelines for coding agents |
| JuliusBrussee/caveman | `41d4d9a` · 2026-11-29 | Apache 2.0 | 22 | 2,077 · 132 | Terse response style and token-saving workflows |
| nidhinjs/prompt-master | `49b3a72` · 2026-10-22 | MIT | 1 | 66 · 12 | Prompt writing for other AI tools (about 4,900 words) |
| Jakeschincariol/replica-skill | `77c9436` · 2026-10-03 | MIT | 11 | 1 · 1 | Clean-room recreation of existing apps |
| Laith0003/ux-skill | `b0a3aff` · 2026-11-12 | MIT | 1 | 930 · 5 | Design engine (Python package) and Figma integration |
| skills.sh | — | — | — | — | Directory and leaderboard of skill packages; installed with the `skills` CLI |
| anthropics/skills | `6e83444` · 2026-12-01 | Apache 2.0 (per skill) | 20 | 65 · 18 | Official skills: design, documents, MCP, testing |
| openai/skills | `49f948f` · 2026-06-23 | Per skill: Apache 2.0 for most; Figma and Notion skills under their own terms | 43 | 114 · 36 | Official curated skills |
| vercel-labs/agent-skills | `5a37a63` · 2026-11-20 | MIT | 9 | 284 · 37 | React, React Native and web interface guidelines |
| trailofbits/skills | `149d7b2` · 2026-11-12 | CC BY-SA 4.0 | 99 | 237 · 67 | Security review, static analysis and fuzzing |
| VoltAgent/awesome-agent-skills | `e299ea5` · 2026-11-29 | MIT | — | 1,185 · 392 | Directory of skills, not skills |
| probabl-ai/skills | `23ebe65` · 2026-11-20 | BSD 3-Clause | 26 | 128 · 8 | Machine learning methodology with scikit-learn, with evals |
| K-Dense-AI/scientific-agent-skills | `4c84072` · 2026-11-30 | MIT | 177 | 767 · 65 | Scientific and data analysis skills |
| Kilo-Org/skills | `a30ff33` · 2026-06-23 | MIT | 3 | 9 · 4 | Data investigation and notebooks |
| ECC (reused) | `4adeee67` · 2026-11-19 | MIT | 328 | — | Selective adoption (ADR-002) |
| wshobson/agents (reused) | `e66c24f` · 2026-12-02 | MIT | 185 | — | Domain skills |
| Superpowers (reused, baseline) | `22f0b46` · 2026-11-03 | MIT | 15 | — | Adopted methodology (ADR-001) |

### skills.sh and the `skills` CLI

skills.sh is Vercel's directory and leaderboard for skill packages. Packages are installed with the `skills` CLI (`npx skills add <owner/repo>`, source `vercel-labs/skills`), which installs into the project's agent directories by default or into the user directory with `-g`, supports OpenCode, Claude Code, Codex and Cursor among many agents, can list and select skills (`--list`, `--skill`), and can run a skill without installing it (`skills use`). Telemetry is disabled with `DO_NOT_TRACK=1`. The CLI is a candidate installation route for the setup automation (ADR-007, T-125); it is not adopted here.

## 3. Registered Sources

| Source | Finding | Outcome |
|---|---|---|
| karpathy-skills | One short skill (365 words): think before coding, state assumptions, prefer the simplest approach, stop and ask when unclear. Matches the project's approval-gated way of working; no domain overlap with Superpowers | Selected (cross-cutting) |
| caveman | Changes the response style to terse text for the whole session to save tokens; its other skills (review, refactor, verify) overlap with Superpowers | Reference |
| prompt-master | Writes prompts for other AI tools; long and overlapping with the AI engineering skills | Reference |
| replica | Recreates the behavior of existing apps; single commit; depends on external services and carries trademark and terms-of-use caveats | Reference |
| ux-skill | Needs its Python engine installed; promising for design systems, but must be tested with the setup before adoption | Candidate (to test with T-123 and T-125) |
| skills.sh | Directory and installer, not a skill | Reference; installer noted for T-125 |

## 4. Domain Comparison

| Domain | Candidates compared | Selected | Main reason |
|---|---|---|---|
| Backend | ECC `python-patterns`, `python-testing`, `fastapi-patterns`, `django-patterns`, `postgres-patterns`, `api-design`, `database-migrations`; wshobson `python-code-style`, `async-python-patterns`, `fastapi-templates`, `python-testing-patterns`, `api-design-principles`, `postgresql-table-design`, `sql-optimization-patterns`; Trail of Bits `modern-python` | ECC `python-patterns`, `python-testing`, `fastapi-patterns`, `api-design` | Complete, procedural and consistent with the ECC agents already adopted |
| UI/UX design | Anthropic `frontend-design`, `theme-factory`; Vercel `web-design-guidelines`; ECC `design-system`, `frontend-design-direction`, `accessibility`; wshobson `design-system-patterns`, `accessibility-compliance`; ux-skill; replica `replica-design` | Anthropic `frontend-design`; Vercel `web-design-guidelines`; ECC `accessibility` | Distinctive visual design grounded in the subject; UI review against rules pinned to an upstream commit and SHA-256; WCAG 2.2 for web and mobile |
| Frontend | Vercel `react-best-practices`, `composition-patterns`; ECC `frontend-patterns`, `react-patterns`, `typescript-patterns`, `e2e-testing`; wshobson `modern-javascript-patterns`, `typescript-advanced-types`, `e2e-testing-patterns`; Anthropic `webapp-testing`; OpenAI `playwright` | Vercel `react-best-practices`; Anthropic `webapp-testing` | Rules from the framework's maintainers; browser testing of local apps with Playwright |
| Cybersecurity | OpenAI `security-best-practices`, `security-threat-model`; ECC `security-review`, `security-scan`, `web-perimeter-owasp-2025-audit`; Trail of Bits `semgrep`, `codeql`, `differential-review`, `sharp-edges`, `secure-workflow-guide`; wshobson `attack-tree-construction`, `auth-implementation-patterns` | ECC `security-review`; OpenAI `security-threat-model`; Trail of Bits `semgrep`, `differential-review` | Checklist for secure code; repository-grounded threat modeling; static analysis and security review of changes from a security firm |
| AI engineering | Anthropic `mcp-builder`, `claude-api`; ECC `eval-harness`, `cost-aware-llm-pipeline`, `prompt-optimizer`, `iterative-retrieval`, `mcp-server-patterns`; wshobson `eval-harness-first`, `evaluation-methodology`, `embedding-strategies`, `rag-implementation`, `prompt-engineering-patterns`, `llm-evaluation` | Anthropic `mcp-builder`; wshobson `rag-implementation`, `llm-evaluation` | Building MCP servers; RAG systems; evaluation of LLM applications. `claude-api` is provider-specific |
| Machine learning | probabl-ai `build-ml-pipeline`, `evaluate-ml-pipeline`, `frame-ml-problem`, `audit-ml-pipeline`; K-Dense `scikit-learn`, `shap`; ECC `pytorch-patterns`, `ml-adoption-playbook`; wshobson `ml-pipeline-workflow` | probabl-ai `frame-ml-problem`, `build-ml-pipeline`, `evaluate-ml-pipeline` | Methodology first (framing, baselines, evaluation) with core libraries; each skill ships evals; the authors report testing with Claude Code, OpenCode, Cursor and GitHub Copilot; skills work alone and only mention companions when installed |
| Data analysis | K-Dense `exploratory-data-analysis`, `statistical-analysis`, `polars`, `seaborn`, `scientific-visualization`; probabl-ai `explore-ml-data`, `plot-ml-figure`; Kilo `data-investigation`; OpenAI `jupyter-notebook`; wshobson `data-storytelling`, `kpi-dashboard-design`; Anthropic `xlsx` | K-Dense `statistical-analysis`, `scientific-visualization`; OpenAI `jupyter-notebook` | Test selection with assumption checks and effect sizes; figures that never alter or invent data; notebook creation. K-Dense's EDA skill targets scientific file formats |
| Data engineering | wshobson `airflow-dag-patterns`, `dbt-transformation-patterns`, `data-quality-frameworks`, `spark-optimization`; ECC `clickhouse-io`; K-Dense `dask` | wshobson `data-quality-frameworks`, `airflow-dag-patterns` | Data validation and contracts; orchestration. dbt is the alternative for analytics engineering |
| DevOps and infrastructure | ECC `docker-patterns`, `deployment-patterns`, `kubernetes-patterns`, `terraform-patterns`; wshobson `github-actions-templates`, `deployment-pipeline-design`, `gitops-workflow`; OpenAI `gh-fix-ci`; Trail of Bits `devcontainer-setup` | ECC `docker-patterns`; wshobson `github-actions-templates` | Containers for local development and security; CI workflows |
| Mobile | Vercel `react-native-skills`; ECC `react-native-patterns`, `dart-flutter-patterns`, `flutter-dart-code-review`; wshobson `react-native-architecture`, `react-native-design`, `mobile-android-design` | Vercel `react-native-skills`; ECC `dart-flutter-patterns` | One skill per cross-platform framework |

In total 110 candidates were compared: 104 in the domain table and the six registered sources.

## 5. Security Review

- Selected skills with scripts: Anthropic `webapp-testing` (starts a local server with `subprocess` to test it), OpenAI `jupyter-notebook` (creates a notebook file), K-Dense `scientific-visualization` and `statistical-analysis` (plotting and assumption checks), Trail of Bits `semgrep` (generates and runs the scan commands, merges SARIF output). No dynamic code or secret access was found; URLs in K-Dense's palettes are citations.
- Network access: Trail of Bits `semgrep` downloads rulesets from the Semgrep registry and clones third-party rule repositories. It forces `--metrics=off` on every command and presents the scan plan for explicit approval before running. Anthropic `mcp-builder` includes an optional evaluation script (`scripts/evaluation.py`) that calls the Anthropic API through its SDK (the SDK reads the API key from the environment) and connects to the MCP server under test, locally or over HTTP; the guidance for building servers does not depend on it. No other selected skill calls the network in its scripts.
- Vercel's `web-design-guidelines` pins its rules to an upstream commit with a SHA-256 hash and tells the agent not to fetch them, which avoids silent rule changes.
- openai/skills mixes licenses: the Figma skills and the Notion skills carry their own terms and are not candidates.

## 6. Licenses

All selected skills have OSI-approved licenses except the two from Trail of Bits, licensed CC BY-SA 4.0 (including the helper scripts bundled with `semgrep`). On 2026-12-02 the maintainer decided to accept Creative Commons BY and BY-SA licenses for skills, because skills are mainly content (instructions), with attribution and the same license for modified copies. The rule is recorded in the ADR of this phase.

## 7. Notes for the Architecture Review

1. Confirm the 29 skills approved by the maintainer on 2026-12-02.
2. Record the license rule for skills (OSI-approved, or CC BY or CC BY-SA for skill content).
3. Keep ux-skill as a candidate to test with the setup, and the `skills` CLI as a candidate installation route for T-125.
4. Record the domain coverage of the skills layer.

## 8. Sources Consulted

- Clones of the repositories listed in section 2.
- skills.sh and the `skills` CLI: https://vercel.com/blog/introducing-skills, https://vercel.com/docs/agent-resources/skills, https://github.com/vercel-labs/skills

---

# Iteration 2 (2026-12-03)

**Scope:** design skills from the Threads thread proposed by the maintainer on 2026-12-03, for the UI/UX design and frontend domains. Method as in section 1; repositories cloned on 2026-12-03.

| Source | License | Last commit | Skills | Finding |
|--------|---------|-------------|--------|---------|
| `pbakaus/impeccable` (`1b869a1`) | Apache-2.0 | 2026-12-03 | 1 skill, 23 commands | Builds on Anthropic's frontend-design; supports the five platforms; bundled scripts and a `localhost` live preview |
| `ibelick/skills` (`d6b14c3`) | MIT | 2026-11-30 | 13 | Instruction-only skills; the `ibelick/ui-skills` repository is the registry and CLI (`npx ui-skills`) |
| `emilkowalski/skills` (`f2a50de`) | MIT | 2026-12-02 | 21 | Animation and interaction skills; instruction-only |
| `uizze/uizze` (`63e3b09`) | MIT | 2026-12-02 | 5 | `anti-ui-slop` works offline; the others rely on a paid connector |
| `Leonxlnx/taste-skill` (`952435f`) | MIT | 2026-11-27 | 1 | About 1,600 files and 150 scripts |
| `Dammyjay93/interface-design` (`2f9be32`) | MIT | 2026-06-20 | 1 | Dashboards and tools |
| `Nutlope/hallmark` (`04977e1`) | MIT | 2026-11-11 | 1 | New sites only; bundled scripts |
| `benjitaylor/skills` (Stageshow) | None | 2026-11-04 | 1 | No license file |
| ThinkUI | Freemium | — | — | Hosted; see RPT-004, Iteration 2 |

## I2.1 Decision councils (2026-12-03)

The maintainer proposed `aiwithremy/claude-skills-llm-council`. It has no license file, nor does the original `karpathy/llm-council`, so it cannot be adopted (ADR-010); it is also a copy of a skill by another author. Licensed alternatives that implement the same protocol (independent advisors, anonymous peer review, chairman synthesis):

| Source | License | Last commit | Finding |
|--------|---------|-------------|---------|
| `aiwithremy/claude-skills-llm-council` (`55ee36e`) | None | 2026-04-26 | Instruction-only; 5 advisors, 5 reviewers and a chairman per run |
| `ngmeyer/skills` — `council-review` (`d0bde94`) | MIT | 2026-11-29 | Maintained collection of eleven skills; reasoning-method advisors, devil's advocate against the consensus, `--quick` mode with 5 agent calls, structural test; installs through skills.sh or the Claude Code plugin marketplace |
| `Pawan028/llm-council` (`8742d05`) | MIT | 2026-09-28 | Quick, standard and deep modes; single-chat protocol and adapters for AGENTS.md and Cursor; optional multi-model runner that calls external providers with an API key |
| `gouveaero/llm-council` (`a05f1b3`) | MIT | 2026-11-25 | Single `SKILL.md`, close to the proposed skill |
| `YonasValentin/llm-council` (`c906d33`) | MIT | 2026-04-20 | Skill with prompt references and an HTML report template |
| `tenfoldmarc/llm-council-skill` (`0dc0327`) | None (README says MIT, no license file) | 2026-04-18 | Not eligible |

Every council skill spends several model calls per run; the cheapest mode found is `council-review --quick` (3 advisors, a devil's advocate and a chairman).
