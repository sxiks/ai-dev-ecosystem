# ADR-006 — Models Layer

- Status: Accepted
- Date: 2026-12-03
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/models/`, local inference utilities, the models update flow (`docs/project/automation-flows.md`), `scripts/new_resource.py`, `scripts/build_catalog.py`
- Amended by: ADR-020 (2026-12-07): option C for paid providers, options B or C for free and open-source models, option A as fallback. Point 6 below is kept as decided on 2026-12-06.

---

## Context

The maintainer asked for free and open alternatives to paid models (T-121): open-weight models that run on a test machine and free API tiers, kept up to date. The number was reserved in 2026-12. Research: RPT-007. Hardware: a GPU workstation and a light laptop.

---

## Decision

1. Models are recorded in `sources/models/` with IDs `MDL-NNN`: local open-weight models and hosted free tiers. Inference programs (Ollama, llama.cpp, llmfit) are utilities (`UTL-NNN`).
2. Every model file records, in addition to the resource fields: license; size per quantization and memory needed; whether it fits the test machines; tool calling; how each platform connects to it; data policy of hosted tiers; and the date the figures were checked (Last review).
3. Free-tier limits, catalogs and data policies change often. They are dated observations: the models update flow re-checks files whose Last review is older than 30 days, and a file with figures older than 90 days is not used for decisions until re-checked.
4. **Privacy rule:** a provider whose free tier may use prompts for training is never used with private code, client code or the maintainer's study and partner repositories (for example educational projects). Such providers are marked in their file.
5. Local models run on a GPU workstation through Ollama with its Vulkan backend (the Polaris (RX 400/500) is not supported by ROCm). a light laptop uses hosted tiers for agent work; local models there are limited to small completion models.
6. **Model responsibilities** (added on 2026-12-06, RPT-012; accepted by the maintainer on 2026-12-06): the first Phase 8 configuration uses one model per platform session for every agent, subagent and profile (option A). Options B (one model per role) and C (main model, escalation and cheap helpers) stay documented in RPT-012 with their per-platform settings; switching only changes the model fields of the profile renderings and is recorded in an ADR. Extra models, paid providers and orchestration systems are never turned on automatically.

---

## Consequences

### Positive

- Development without a paid subscription is possible on both machines, with known limits.

### Negative

- Local agent work on a GPU workstation is slow compared with hosted models, especially with dense models.
- Model files need regular re-checks.

---

## Related Decisions

- ADR-005 — Multi-Platform Component Model
- ADR-014 — Setup Phase and Automation Flows in the Roadmap
