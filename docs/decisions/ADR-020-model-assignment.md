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
| Free hosted or open-source models (OpenCode 2, Gemini CLI with an unpaid key, local models on a GPU workstation) | B or C, both rendered; the maintainer chooses per case | Models for each tier and role are chosen in T-136, after the GPU measurement (T-89) and the quota checks; unknown until then |
| Only one model available | A, fallback | Every tier and role uses that model |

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
- Free-model assignments stay unknown until T-136.

---

## Related Decisions

- ADR-006 — Models Layer (amended)
- ADR-019 — Subagent Layer
