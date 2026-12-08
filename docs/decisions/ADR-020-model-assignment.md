# ADR-020 — Model Assignment by Provider

- Status: Accepted
- Date: 2026-12-07
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: Model assignment of every agent, subagent and profile; `docs/project/usage-guide.md`; renderings of T-135; model choice of T-136
- Amends: ADR-006 (point 6, model responsibilities: option A as the first configuration), RPT-012 section 3

---

## Context

ADR-006 (amended on 2026-12-06) made option A, one model per session, the first Phase 8 configuration and kept options B (one model per role) and C (main model, escalation and cheap helpers) prepared. RPT-014 found two facts that change the picture: the Superpowers subagent templates ask for a model per subagent by task difficulty, and all five platforms now accept a model per subagent (RPT-012 recorded Gemini CLI as unsupported; its official subagents page now documents a `model` field). On 2026-12-07 the maintainer chose to split small responsibilities across models and subagents.

---

## Alternatives

1. Keep option A. Not chosen by the maintainer.
2. Option B everywhere. Rejected for paid providers: more providers to keep working and costs hard to predict (RPT-012).
3. Option C for paid providers; B or C, chosen per case, for free and open-source models. **Chosen.**

---

## Decision

### 1. Two values per agent and subagent

Each adopted or selective agent and subagent file records `Model assignment` as `C: <tier> · B: <role>`.

| Option C tier | Use |
|---------------|-----|
| `helper` | Searches, lookups, log reading, short reviews, commit messages, mechanical implementation tasks |
| `main` | The session model: integration work, reviews, most agents |
| `escalation` | Final whole-branch review, architecture, threat modeling |

| Option B role | Use |
|---------------|-----|
| `plan` | Planning and design |
| `build` | Implementation and fixing |
| `review` | Review and audit |
| `search` | Exploration and research |
| `docs` | Documentation and Git messages |

The files store only tier and role. Which model fills each tier or role is a table of the renderings (T-135), so changing a model never touches agent or subagent files.

### 2. By provider

| Provider case | Option | Assignment |
|---------------|--------|------------|
| Paid (Claude subscription on Claude Code) | C, active | `main`: the session model (Sonnet); `escalation`: Opus; `helper`: Haiku (RPT-012 section 3.3) |
| Free hosted or open-source models (OpenCode 2, Gemini CLI with an unpaid key, local models on a GPU workstation) | B or C, both rendered; the maintainer chooses per case | Chosen in T-136. OpenCode 2 with hosted free models and with a local model: see the T-136 result below. Gemini CLI: unknown until its test |
| Only one model available | A, fallback | Every tier and role uses that model |

T-136 result for OpenCode 2 with hosted free models, option C (chosen by the maintainer on 2026-12-07 after a tool-use test with OpenCode 2.4.5; evidence in MDL-006, MDL-008 and MDL-009):

| Tier | OpenCode 2 setting | Model |
|------|--------------------|-------|
| `main` | Global `model` (inherited by `build`, `plan` and `general`) | Gemini 3.5 Flash-Lite through the `google` provider (MDL-006); Gemini 3.6 Flash until 2026-12-08 |
| `helper` | `agents.explore.model` | `nvidia/nvidia/nemotron-3.5-lightning-30b-a3b` (MDL-009) |
| `escalation` | Chosen by hand with `/models` until an escalation subagent is rendered (T-135) | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` (MDL-008) |
| Fallback for `main` | Chosen by hand when the Google quota ends | `nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b` (MDL-009) |

Local model on a GPU workstation profile (2026-12-07): `ollama/gpt-oss-20b-cpu`, a CPU-only variant of gpt-oss-20b with a 16K context (MDL-002), is the private fallback for repositories where the hosted providers are not allowed. It handles tools but takes minutes per first answer; GPU runs failed on an AMD Polaris card and are re-tested after each Ollama update.

`main` and `helper` use different providers, so searches do not spend the `main` quota. On 2026-12-08 the free Gemini 3.6 Flash and 3.8 Flash models often refused requests with "high demand" (MDL-006), so the maintainer moved `main` to Gemini 3.5 Flash-Lite, which kept answering. Flash-Lite handled everyday tool use but failed a long, multi-phase skill (SKL-068): switch to the fallback for heavy work. Groq's free tier was left out: its per-minute token limit is smaller than one agent request (MDL-004). These providers may use prompts (ADR-006): public or personal non-sensitive repositories only.

Codex CLI and Grok Build follow the case of the account in use. Superpowers task difficulty maps to the tiers: mechanical tasks to `helper`, integration to `main`, architecture and final review to `escalation`.

### 3. Per-platform setting

| Platform | Field |
|----------|-------|
| Claude Code | `model:` per subagent file (`haiku`, `opus`, `inherit`); `CLAUDE_CODE_SUBAGENT_MODEL` stays unset because it forces one model on every subagent |
| OpenCode 2 | `model: provider/model` per agent file |
| Codex CLI | `model` and `model_reasoning_effort` per TOML agent |
| Gemini CLI | `model` per subagent (default `inherit`) |
| Grok Build | `model` per subagent (`inherit`, `fast` or a model ID) |

### 4. Limits

- Turning on a paid provider, an extra model or an orchestration system is never automatic.
- The fallback chain and privacy rules of RPT-011 and ADR-006 apply: for educational, partner, client and private repositories, providers that may train on prompts are skipped.
- Costs are measured with ccusage (T-128) before tiers are widened.
- Forum reports say Grok Build sometimes ignores a subagent's `model` field (not official); the Phase 8 tests check it.

---

## Consequences

### Positive

- Small tasks use cheaper models; hard decisions get the strongest model.
- Switching between A, B and C changes one rendering table.

### Negative

- More configuration to test on each platform.
- The Gemini CLI free-model assignment stays unknown until its T-136 test.

---

## Related Decisions

- ADR-006 — Models Layer (amended)
- ADR-019 — Subagent Layer
