# Setup

The main goal of this project: install and configure every adopted component on every target platform with a single, reproducible process, starting from a clean machine (ADR-007). Why and for whom: [docs/project/vision.md](../project/vision.md).

---

## How a Setup Step Is Born

```mermaid
flowchart LR
    A["Adopted<br/>in a review or ADR"] --> D["Documented<br/>setup hub, outside the repository (T-123)"]
    D --> T["Tested<br/>on the test machines"]
    T --> S["Automated<br/>scripts/ in this repository (T-125)"]
```

- Only adopted resources enter the setup (catalog: [sources/CATALOG.md](../../sources/CATALOG.md)).
- A step is written into this repository only after it has been tested on a test machine. Until then it lives in the setup hub of the project dashboard, outside the repository (T-123).
- Adapter files that translate a component to a platform's format are kept next to the setup automation (ADR-005, ADR-007).
- Credentials come from environment variables and are never stored in the repository (ADR-011).
- The operating system part (packages, dotfiles) stays outside this project ([vision](../project/vision.md#desired-end-state)).

## Current State

| Platform | Documented | Tested | Automated | Platform notes |
|----------|-----------|--------|-----------|----------------|
| OpenCode (OpenCode 2) | Yes, setup hub (T-123) | Yes, both reference machine profiles (T-127; T-104 rounds 1 and 2) | No (T-125) | Locations and formats: [PLT-001](../../sources/platforms/PLT-001-opencode.md). Recommended configuration: [ADR-012](../decisions/ADR-012-opencode-2-target.md) |
| Claude Code | Yes, setup hub (T-123) | Yes, both reference machine profiles (T-127; T-104 rounds 1 and 2) | No (T-125) | [PLT-002](../../sources/platforms/PLT-002-claude-code.md) |
| Codex CLI | No | No | No | [PLT-003](../../sources/platforms/PLT-003-codex-cli.md) |
| Gemini CLI | No | No | No | [PLT-004](../../sources/platforms/PLT-004-gemini-cli.md) |
| Grok Build (formerly Cursor) | No | No | No | [PLT-005](../../sources/platforms/PLT-005-grok-build.md) |

What each platform will receive is the set of adopted resources and their compatibility, in the catalog (Platform Compatibility). How each value moves from documented to tested: [compatibility-testing.md](./compatibility-testing.md) (RPT-013). What a machine needs first: [requirements.md](./requirements.md).

## Check a Machine

`python3 scripts/ai_dev_setup.py check --machine gpu-workstation` (or `light-laptop`, the profiles of [requirements.md](./requirements.md)) compares a machine with the tested steps listed in `scripts/setup/manifest.toml` and changes nothing (ADR-024). Each line names the resource file that records the step.

Tested on GPU workstation profile, 2026-12-08 and Tested on light laptop profile, 2026-12-08: every applicable component was OK except OpenCode 2, because the version pattern did not match the `opencode v2.4.5` output; the pattern was corrected the same day. On the light laptop profile the two local-model components were skipped.

Install steps are added one at a time (ADR-024, section 6). `python3 scripts/ai_dev_setup.py install agents --machine <profile>` shows which global agent files are new, changed or the same; with `--apply` it asks for confirmation, backs up the files it replaces under `~/.cache/ai-dev-ecosystem/backups/` and writes the rest, without deleting anything. Not tested on the reference machines yet. The check confirms that each agent file exists, not that its content matches the rendering; the install preview shows that.

## Models per Machine Profile

Free or local models chosen in RPT-007 ([ADR-006](../decisions/ADR-006-models-layer.md)); figures are dated and re-checked every 30 days. Results on OpenCode 2 (2026-12-07, T-136): the hosted models were tested (MDL-004 to MDL-006, MDL-008, MDL-009); MDL-002 runs CPU-only, because mixture-of-experts models failed on the GPU through Vulkan; MDL-001 and MDL-003 were not tested. The tiers in use are in [ADR-020](../decisions/ADR-020-model-assignment.md).

| Profile | Local models (through [Ollama](../../sources/utilities/UTL-018-ollama.md), Vulkan backend) | Hosted free tiers |
|---------|-------------|-------------------|
| GPU workstation (about 32 GB RAM, 8 GB GPU with Vulkan) | [MDL-001](../../sources/models/MDL-001-qwen3-coder-30b-a3b.md) Qwen3-Coder 30B-A3B, [MDL-002](../../sources/models/MDL-002-gpt-oss-20b.md) gpt-oss-20b, [MDL-003](../../sources/models/MDL-003-devstral-small-2.md) Devstral Small 2 (slow: dense model) | As for a light laptop |
| Light laptop (about 12 GB RAM, integrated graphics) | None for agent work | [MDL-004](../../sources/models/MDL-004-groq-free-tier.md) Groq, [MDL-006](../../sources/models/MDL-006-gemini-api-free-tier.md) Gemini API (privacy rule of ADR-006), [MDL-005](../../sources/models/MDL-005-openrouter-free.md) OpenRouter (selective) |

How each platform connects to each model is in the model files; the free alternative agent for these models is [PLT-006](../../sources/platforms/PLT-006-qwen-code.md) Qwen Code.

## Agentic Development Environments

[UTL-022](../../sources/utilities/UTL-022-emdash.md) Emdash Classic and [UTL-023](../../sources/utilities/UTL-023-orca.md) Orca (adopted, RPT-008) run several platforms in parallel worktrees and are the base of the setup guides (T-123); [UTL-024](../../sources/utilities/UTL-024-claude-squad.md) Claude Squad is the light option for the light laptop profile.

## Next Steps

These tasks form Phase 8, Setup and Migration, which starts after Phase 7 (ADR-014).

| Task | What it delivers |
|------|------------------|
| T-127 | Test machines on OpenCode 2 with the recommended configuration of ADR-012 (completed on 2026-12-08) |
| T-123 | Setup steps for every platform in the setup hub, growing with every adoption |
| T-104 | Real compatibility tests, which turn "documented" values into tested ones |
| T-125 | Component manifest, installer and adapter files in `scripts/` (ADR-024), for tested steps only |

Setup tests resumed with T-127 on 2026-12-07; rounds 1 and 2 of T-104 ran on 2026-12-08.
