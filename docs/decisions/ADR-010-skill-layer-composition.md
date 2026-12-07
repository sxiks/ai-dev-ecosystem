# ADR-010 — Skill Layer Composition

- Status: Accepted
- Date: 2026-12-02
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `sources/skills/`

---

## Context

Phase 3 researched skills for the ten development domains of ADR-009 (`research/reports/RPT-003-skills.md`). Superpowers (ADR-001) already provides the skills of the engineering workflow: test-driven development, planning, debugging, verification and code review. The architecture review (`docs/reviews/RPT-003-architecture-review.md`) compared 110 candidates; the maintainer approved 29 skills and a license rule for skills on 2026-12-02.

---

## Alternatives

1. Superpowers only. Rejected: it does not cover the development domains.
2. Install whole skill collections. Rejected: they duplicate Superpowers and each other, and add hundreds of skills that are not needed.
3. Superpowers plus skills chosen one by one per domain. **Chosen.**

---

## Decision

### 1. Two levels

| Level | Components |
|-------|------------|
| Workflow skills | Superpowers' 15 skills (ADR-001) |
| Domain skills | The 29 skills listed in `docs/reviews/RPT-003-architecture-review.md` (Selected Skills): one cross-cutting skill (`karpathy-guidelines`) and at least two per development domain |

### 2. Rules for the skill layer

- A new skill enters only after a comparison of its full text with the alternatives for the same need, and it must not duplicate a Superpowers skill.
- Licenses: OSI-approved, or Creative Commons BY or BY-SA for skills (instructions, references and any helper scripts they bundle). Skills under CC BY-SA keep their attribution and license, and modified copies keep the same license; the resource file records the license.
- License evidence (added on 2026-12-06, RPT-010; accepted by the maintainer on 2026-12-06): an explicit license declaration in the README or in a manifest (`plugin.json`, `package.json`, `pyproject.toml`) is valid evidence even without a separate LICENSE file; the resource file names where the declaration is. Without any declaration no license is assumed and the skill is not adopted (SKL-063 precedent). Skills under CC BY keep the attribution (author, license, link, changes) in any copy the project redistributes.
- Scripts bundled with a skill are read before adoption. Skills that run dynamic code or read secrets without need are not adopted; network access must be needed for the task, stated in the resource file and subject to the user's approval at run time.
- Skills are kept in their source format (`SKILL.md`). Compatibility stays `Not Verified` until tested (ADR-005); installation belongs to the setup automation (ADR-007).

### 3. Candidates and references

- Candidate: ux-skill (needs its engine installed; tested with the setup).
- Candidate installation route: the `skills` CLI of skills.sh (T-125).
- Reference only: caveman, prompt-master, replica-skill, Kilo-Org/skills, skills.sh and VoltAgent/awesome-agent-skills (directories).

---

## Consequences

### Positive

- Every development domain has at least two skills, chosen on their own text.
- The workflow and the domain knowledge are separated: Superpowers drives the work, domain skills add knowledge.

### Negative

- 29 skills plus Superpowers is a large set; skills that are rarely used may be pruned after testing.
- Two skills carry a share-alike license, which applies to any modified copy.

---

## Related Decisions

- ADR-001 — Primary Engineering Methodology
- ADR-002 — Selective ECC Adoption
- ADR-005 — Multi-Platform Component Model
- ADR-007 — Platform Setup Automation in This Repository
- ADR-009 — Development Domain Coverage
