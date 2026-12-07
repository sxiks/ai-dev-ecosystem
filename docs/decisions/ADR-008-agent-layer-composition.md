# ADR-008 — Agent Layer Composition

- Status: Accepted
- Date: 2026-12-02
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/agents/`
- Amended by: ADR-009 (2026-12-02): twelve domain agents added to the standalone agents; nineteen in total. The text below is kept as decided.
- Amended by: ADR-019 (2026-12-07): the subagent level gets its own resource files (SAG-001 to SAG-028); AGT-041 to AGT-043 added.

---

## Context

Phase 2 researched twelve agent sources in two iterations (`research/reports/RPT-002-agents.md`). Its architecture review (`docs/reviews/RPT-002-architecture-review.md`) found that Superpowers, adopted as the engineering methodology (ADR-001), already contains the subagent prompts for the core roles inside its workflow, and that the other sources mostly add domain specialists of very uneven quality.

The maintainer decided to add a library of standalone agents on top of Superpowers, chosen agent by agent from open-source sources.

---

## Alternatives

1. Superpowers only; no standalone agents. Rejected by the maintainer: standalone tasks outside the Superpowers workflow need their own agents.
2. Superpowers plus a few domain specialists, without role agents. Not chosen: the maintainer asked for role agents as well.
3. Superpowers plus a library of standalone role agents and domain specialists, chosen agent by agent. **Chosen.**
4. Adopt one whole collection (for example agency-agents or OpenAgentsControl). Rejected: whole collections duplicate Superpowers, exceed what is needed, and OpenAgentsControl's agents only work inside its own system.

---

## Decision

### 1. Two levels

| Level | Components | When |
|-------|------------|------|
| Workflow subagents | Superpowers' implementer, task reviewer and code reviewer, and its debugging and verification skills (ADR-001) | Inside the Superpowers workflow |
| Standalone agents | The seven agents below | Standalone tasks outside that workflow |

### 2. Standalone agents

| Agent | Source |
|-------|--------|
| `planner` | ECC (ADR-002) |
| `code-reviewer` | ECC (ADR-002) |
| `tdd-guide` | ECC (ADR-002); test commands adapted from npm to pytest |
| `python-reviewer` | ECC (ADR-002) |
| `sql-pro` | wshobson/agents |
| `debugger` (incident-response) | wshobson/agents |
| `security-reviewer` | ECC (ADR-002); audit commands adapted from npm to pip-audit |

### 3. Rules for the agent layer

- A new agent enters only after a comparison of its full text with the alternatives for the same role.
- Sources must have an OSI-approved license.
- Agents that depend on other agents or on a framework to work are not adopted alone; their system is evaluated as a whole.
- Each agent keeps its original license and notices.
- Agents are kept in their source format; platform adapters follow ADR-005 and are stored with the setup automation (ADR-007). Compatibility stays `Not Verified` until tested.

### 4. Postponed and reference sources

- Postponed: a documentation agent (no portable candidate) and a data engineering agent (wshobson's `data-engineer` is the leading candidate).
- Reference only: OpenAgentsControl, ruflo, agency-agents, VoltAgent/awesome-claude-code-subagents, davepoon/claude-code-subagents-collection, 0xfurai/claude-code-subagents.
- Rejected: Multica (license).

---

## Consequences

### Positive

- Each agent is the best available for its role on the evidence read, not a by-product of a large collection.
- The agent layer stays small: seven agents plus Superpowers.
- Agents from ECC follow the selective adoption already decided in ADR-002.

### Negative

- Two code reviewers coexist (Superpowers' and ECC's); the split by context (inside or outside the Superpowers workflow) must be respected.
- Two agents need their commands adapted from JavaScript tooling to Python tooling before use.
- None of the agents has been tested on a platform yet (T-104).

---

## Related Decisions

- ADR-001 — Primary Engineering Methodology
- ADR-002 — Selective ECC Adoption
- ADR-004 — Resource Lifecycle and Status Vocabulary
- ADR-005 — Multi-Platform Component Model
- ADR-007 — Platform Setup Automation in This Repository
- ADR-009 — Development Domain Coverage (amends this ADR)
