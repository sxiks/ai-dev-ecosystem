# ADR-017 — Repository Map

- Status: Accepted
- Date: 2026-12-06
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: repository responsibilities, `docs/setup/` (Guides), RPT-012 §6
- Amends: ADR-007 (Guides table: future of `ai-workspace`)
- Amended by: ADR-022 (2026-12-07): the system repository is not named; it stays outside this project.

---

## Context

ADR-007 (2026-12-02) moved platform setup automation and adapter files into this repository and left `ai-workspace` with "a different purpose, not defined yet". RPT-012 revision 1 (2026-12-06) placed profiles and templates in `ai-workspace` by mistake. On 2026-12-06 the maintainer decided the full map: no `ai-workspace` in Phase 8, the operational configuration in this repository, and a separate repository for AI experiments planned for later (RPT-012 §6).

---

## Alternatives

1. Create `ai-workspace` for profiles and templates. Rejected by the maintainer: it splits configuration from the decisions that govern it.
2. Put experiments (model comparisons, benchmarks, provider tests) in this repository. Rejected: experiments produce large, short-lived results that would bury the knowledge base.
3. This repository holds research, decisions and operational configuration; the system setup (outside this project) holds the operating system; a future repository holds experiments. **Chosen.**

---

## Decision

### 1. Responsibilities

| Repository | State | Responsible for |
|------------|-------|-----------------|
| `ai-dev-ecosystem` (formerly `ai-knowledge-base`) | Active | Research, documentation and decisions; configuration and maintenance of agents; domain and platform profiles; selection, organization and installation of skills; workflow design and documentation; operational settings and templates; manuals, procedures and tracking; setup automation of the AI platforms (ADR-007) |
| System setup (outside this project) | — | Operating system, dotfiles, package installation and configuration of development tools |
| `ai-lab` (AI experimentation) | Planned, not created | Experiments and evaluations of paid, free, local and uncensored models and their limits; comparisons; provider, API, interface and tool tests; benchmarks; configurations and conclusions. Conclusions that change the ecosystem return to this repository as reports and ADRs |
| `ai-workspace` | Not created in Phase 8 | No responsibilities |

### 2. Names (decided on 2026-12-06)

- This repository will be renamed **`ai-dev-ecosystem`** (from `ai-knowledge-base`).
- The experimentation repository will be called **`ai-lab`** when it is created.
- The system setup stays outside this project.

The rename was carried out after Phase 7 closed, as its own change (T-129), with the impact list of RPT-012 §6.3. GitHub redirects the former URL.

### 3. History

Earlier mentions of `ai-workspace` in ADR-005, ADR-007 and the CHANGELOG are historical and stay as written.

---

## Consequences

### Positive

- One place for decisions and the configuration that applies them.
- Experiments get room without cluttering the knowledge base.

### Negative

- This repository grows: the configuration layout must be kept clear (T-125).
- A rename later touches paths on the test machines, the dashboard and Engram project names.

---

## Related Decisions

- ADR-005 — Multi-Platform Component Model
- ADR-007 — Platform Setup Automation in This Repository (amended by this ADR)
- ADR-014 — Setup Phase and Automation Flows in the Roadmap
