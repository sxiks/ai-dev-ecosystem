# Architecture Review Report

Report ID: RPT-003

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-02

Reviewer: Repository Maintainer

Related Research Report:

- RPT-003-skills.md

Related ADRs:

- ADR-001 — Primary Engineering Methodology
- ADR-002 — Selective ECC Adoption
- ADR-009 — Development Domain Coverage
- ADR-010 — Skill Layer Composition

---

# Objective

Review the Phase 3 research and decide which skills the project adopts in the ten development domains of ADR-009.

---

# Executive Summary

941 skills from 16 sources were catalogued and 110 candidates were compared. Superpowers' 15 skills remain the baseline. The maintainer approved 29 skills on 2026-12-02: one cross-cutting skill and at least two per domain, from Anthropic, OpenAI, Vercel, Trail of Bits, ECC, wshobson/agents, probabl-ai, K-Dense and karpathy-skills. The maintainer also decided to accept Creative Commons BY and BY-SA licenses for skills.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Method and sources | Same as Phase 2: full-text comparison across registered, official and domain sources, covering the ten domains |
| Selection | 29 skills (section Selected Skills), approved on 2026-12-02 |
| License of skills | OSI-approved, or CC BY or CC BY-SA for skill content |

---

# Source Evaluation

KES per source, method of `docs/architecture/evaluation-criteria.md`. Community uses commit and author counts because star counts were not available.

| Source | Practical Value (25%) | Compatibility (20%) | Community (15%) | Documentation (15%) | Maintainability (10%) | Learning Value (10%) | Future Potential (5%) | KES | Decision |
|---|---|---|---|---|---|---|---|---|---|
| anthropics/skills | 8 | 8 | 7 | 8 | 8 | 8 | 8 | 7.9 | Selective (3 skills) |
| trailofbits/skills | 8 | 7 | 8 | 8 | 8 | 8 | 7 | 7.8 | Selective (2 skills) |
| vercel-labs/agent-skills | 7 | 8 | 7 | 8 | 8 | 7 | 7 | 7.5 | Selective (3 skills) |
| probabl-ai/skills | 8 | 8 | 5 | 8 | 7 | 9 | 7 | 7.5 | Selective (3 skills) |
| K-Dense-AI/scientific-agent-skills | 7 | 8 | 8 | 8 | 7 | 7 | 7 | 7.5 | Selective (2 skills) |
| multica-ai/andrej-karpathy-skills | 7 | 9 | 5 | 6 | 4 | 8 | 5 | 6.7 | Adopted (1 skill) |
| openai/skills | 6 | 7 | 7 | 7 | 6 | 7 | 6 | 6.6 | Selective (2 skills) |
| Laith0003/ux-skill | 6 | 7 | 5 | 8 | 7 | 6 | 6 | 6.5 | Candidate (test with the setup) |
| JuliusBrussee/caveman | 3 | 8 | 8 | 7 | 8 | 3 | 5 | 6.0 | Reference |
| nidhinjs/prompt-master | 4 | 7 | 5 | 6 | 5 | 6 | 4 | 5.4 | Reference |
| Kilo-Org/skills | 4 | 8 | 3 | 6 | 3 | 5 | 4 | 5.0 | Reference |
| Jakeschincariol/replica-skill | 3 | 7 | 1 | 6 | 2 | 5 | 3 | 4.1 | Reference |

ECC (8/10, RPT-001) and wshobson/agents (8.1, RPT-002 review) were scored earlier and are not rescored; ECC provides 9 skills and wshobson/agents 6. skills.sh and VoltAgent/awesome-agent-skills are directories and are not scored.

---

# Selected Skills

| Domain | Skill | Source | License |
|---|---|---|---|
| Cross-cutting | `karpathy-guidelines` | multica-ai/andrej-karpathy-skills | MIT |
| Backend | `python-patterns` | ECC | MIT |
| Backend | `python-testing` | ECC | MIT |
| Backend | `fastapi-patterns` | ECC | MIT |
| Backend | `api-design` | ECC | MIT |
| UI/UX design | `frontend-design` | anthropics/skills | Apache 2.0 |
| UI/UX design | `web-design-guidelines` | vercel-labs/agent-skills | MIT |
| UI/UX design | `accessibility` | ECC | MIT |
| Frontend | `react-best-practices` | vercel-labs/agent-skills | MIT |
| Frontend | `webapp-testing` | anthropics/skills | Apache 2.0 |
| Cybersecurity | `security-review` | ECC | MIT |
| Cybersecurity | `security-threat-model` | openai/skills | Apache 2.0 |
| Cybersecurity | `semgrep` | trailofbits/skills | CC BY-SA 4.0 |
| Cybersecurity | `differential-review` | trailofbits/skills | CC BY-SA 4.0 |
| AI engineering | `mcp-builder` | anthropics/skills | Apache 2.0 |
| AI engineering | `rag-implementation` | wshobson/agents | MIT |
| AI engineering | `llm-evaluation` | wshobson/agents | MIT |
| Machine learning | `frame-ml-problem` | probabl-ai/skills | BSD 3-Clause |
| Machine learning | `build-ml-pipeline` | probabl-ai/skills | BSD 3-Clause |
| Machine learning | `evaluate-ml-pipeline` | probabl-ai/skills | BSD 3-Clause |
| Data analysis | `statistical-analysis` | K-Dense-AI/scientific-agent-skills | MIT |
| Data analysis | `scientific-visualization` | K-Dense-AI/scientific-agent-skills | MIT |
| Data analysis | `jupyter-notebook` | openai/skills | Apache 2.0 |
| Data engineering | `data-quality-frameworks` | wshobson/agents | MIT |
| Data engineering | `airflow-dag-patterns` | wshobson/agents | MIT |
| DevOps and infrastructure | `docker-patterns` | ECC | MIT |
| DevOps and infrastructure | `github-actions-templates` | wshobson/agents | MIT |
| Mobile | `react-native-skills` | vercel-labs/agent-skills | MIT |
| Mobile | `dart-flutter-patterns` | ECC | MIT |

Reasons per domain: RPT-003, section 4. All skills use the Agent Skills format (`SKILL.md`), read by the five target platforms according to their documentation; compatibility stays `Not Verified` until tested (ADR-005, T-104).

---

# Repository Impact

## Architecture

- `docs/decisions/ADR-010-skill-layer-composition.md`

## Knowledge Base

- `sources/skills/`: `SKL-001` (karpathy-skills) updated as adopted, `SKL-009` to `SKL-036` created for the other 28 skills, `SKL-006` and `SKL-007` marked as reference, `SKL-002` to `SKL-005` linked to concrete components
- `research/research-sources.md`: Phase 3 intake register

## Research

- `research/reports/RPT-003-skills.md`

---

# Next Actions

1. Test ux-skill and the `skills` CLI with the setup (T-123, T-125).

---

# Review Status

Research Validated

Architecture Approved

Ready for Knowledge Base Update

# Iteration 2 Addendum (2026-12-03)

Decisions taken by the maintainer on 2026-12-03 for RPT-003, Iteration 2: the proposed selection is approved, references are recorded as resource files too, and SKL-013 frontend-design is kept next to Impeccable.

| Decision | Resources |
|----------|-----------|
| Adopted | SKL-037 Impeccable; SKL-038 to SKL-042 (ibelick: baseline-ui, fixing-motion-performance, fixing-metadata, improve-ui, fixing-accessibility); SKL-043 to SKL-046 (Emil Kowalski: animate, animation-performance, review-animations, fix-layout-shift); SKL-047 anti-ui-slop |
| Reference | SKL-048 Taste Skill, SKL-049 Interface Design, SKL-050 Hallmark, SKL-051 Uizze connector skills |
| Rejected | Stageshow (no license, ADR-010) |

## Decision councils (2026-12-03)

The maintainer asked for a licensed, working alternative to `aiwithremy/claude-skills-llm-council` (no license). Selected: SKL-052 Council Review (`ngmeyer/skills`, MIT), adopted. Reference: SKL-053 LLM Council (Pawan028). Rejected: `aiwithremy/claude-skills-llm-council` and `tenfoldmarc/llm-council-skill` (no license file, ADR-010). Reasons: RPT-003, section I2.1.
