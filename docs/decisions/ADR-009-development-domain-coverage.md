# ADR-009 — Development Domain Coverage

- Status: Accepted
- Date: 2026-12-02
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `research/`, `sources/`, `docs/status/project-status.json`
- Amends: ADR-008 (list of standalone agents)

---

## Context

Until now the research had no explicit list of development domains. In practice it centered on backend work with Python, and the seven agents of ADR-008 cover planning, review, testing, Python, SQL, debugging and security.

On 2026-12-02 the maintainer asked that the project cover, completely and compatibly, the other fields of development: design of pages and applications, frontend, cybersecurity, AI, machine learning and data analysis, plus data engineering, DevOps and infrastructure, and mobile applications. The maintainer also decided that the agents for these domains are researched before Phase 2 closes (RPT-002, Iteration 3).

---

## Alternatives

1. Keep the implicit backend focus. Rejected: it does not cover the maintainer's fields.
2. Close Phase 2 and cover the domains from Phase 3 onward. Not chosen: the agent layer would stay incomplete.
3. Add a separate phase for domain coverage after Phase 5. Not chosen: each layer would be researched twice.
4. Define the domains now, research their agents in Phase 2 (Iteration 3), and require every later phase to cover all of them. **Chosen.**

---

## Decision

### 1. Development domains

| Domain | Scope |
|--------|-------|
| Backend | APIs, services, Python, databases and SQL |
| UI/UX design | Design of web pages and applications, design systems, accessibility |
| Frontend | Web interfaces: HTML, CSS, JavaScript, TypeScript and frameworks |
| Cybersecurity | Secure development, application security review and threat modeling |
| AI engineering | Applications built on language models: prompting, RAG, agents and evaluation |
| Machine learning | Model training, evaluation, deployment and lifecycle |
| Data analysis | Exploratory analysis, statistics and visualization |
| Data engineering | Pipelines, ETL and analytical storage |
| DevOps and infrastructure | Containers, CI/CD, deployment and operations |
| Mobile | Mobile applications (React Native, Flutter and native) |

### 2. Coverage rule

- Every research phase from Phase 3 onward covers all ten domains for its layer (skills, plugins and MCP servers, utilities and methodologies), or records that a domain has no suitable component.
- Coverage is tracked in a domain × layer matrix in `docs/status/project-status.json` (`domain_coverage`).
- Coverage does not change the selection rules: each component is still compared and selected on its own (ADR-002, ADR-008), and compatibility stays `Not Verified` until tested (ADR-005).

### 3. Domain agents added to ADR-008

Selected in the architecture review of RPT-002, Iteration 3 (`docs/reviews/RPT-002-architecture-review.md`, Iteration 3 addendum):

| Domain | Agent | Source |
|--------|-------|--------|
| UI/UX design | `ui-ux-designer` | wshobson/agents |
| UI/UX design | `accessibility-expert` | wshobson/agents |
| Frontend | `frontend-developer` | wshobson/agents |
| Frontend | `typescript-reviewer` | ECC (ADR-002) |
| AI engineering | `ai-engineer` | wshobson/agents |
| AI engineering | `rag-pipeline-reviewer` | ECC (ADR-002) |
| Machine learning | `ml-engineer` | wshobson/agents |
| Data analysis | `data-scientist` | wshobson/agents |
| Data analysis | `data-visualization-engineer` | agency-agents |
| Data engineering | `data-engineer` | wshobson/agents |
| DevOps and infrastructure | `deployment-engineer` | wshobson/agents |
| Mobile | `mobile-developer` | wshobson/agents |

With these, the standalone agents of ADR-008 are nineteen. Cybersecurity is covered by `security-reviewer` (ADR-008); security tools that work as systems are compared in Phase 5.

---

## Consequences

### Positive

- The project covers every field the maintainer works in, with an explicit list that later phases must follow.
- Gaps become visible in the coverage matrix instead of staying implicit.

### Negative

- More research per phase: each layer must be checked against ten domains.
- The agent layer grows from seven to nineteen standalone agents; most come from one source (wshobson/agents), which concentrates the dependency on it.

---

## Related Decisions

- ADR-002 — Selective ECC Adoption
- ADR-005 — Multi-Platform Component Model
- ADR-008 — Agent Layer Composition (amended by this ADR)
