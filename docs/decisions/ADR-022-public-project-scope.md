# ADR-022 — Public Project Scope: No Personal Environment Data

- Status: Accepted
- Date: 2026-12-07
- Decision Makers: Repository Maintainer
- Category: Governance
- Scope: every document of the repository; the `environment` field of the resource files; `docs/setup/`
- Amends: ADR-004 (the `environment` field is removed), ADR-006, ADR-007, ADR-014 and ADR-017 (machine names and the system repository replaced by general wording)

---

## Context

The repository is meant to be a project other people can use. It described the maintainer's own machines (names, hardware, operating system, installed software and configuration) in the workstation page, in reports, decisions and resource files, and in the `environment` field of every resource file. On 2026-12-07 the maintainer decided that personal environment data does not belong in the repository.

---

## Alternatives

1. Keep the data. Rejected by the maintainer.
2. Keep the `environment` field set to `unknown` everywhere. Rejected: a field that never changes carries no information.
3. Remove personal environment data from every document, remove the `environment` field and describe machines only through general reference profiles. **Chosen.**

---

## Decision

1. The repository does not record anyone's machines, hardware, installed software, configuration files, local paths or private repositories.
2. The `environment` field is removed from the resource files, the resource template, `scripts/new_resource.py`, `scripts/build_catalog.py`, `scripts/validate_status.py` and the status file. The other lifecycle fields of ADR-004 stay.
3. `docs/setup/workstation.md` is replaced by `docs/setup/requirements.md`: general requirements and two reference machine profiles (GPU workstation, light laptop).
4. Reports, reviews, decisions and the CHANGELOG are generalized in place: machine names become reference profiles, the operating system becomes Linux, the system repository becomes "the system setup, outside this project", and named study projects become educational repositories.
5. Test results recorded in resource files name a reference profile, a platform version and a component version, never a personal machine.
6. Cleaning the Git history of the same data is a separate operation that rewrites the remote history; it needs its own plan and the maintainer's express authorization.

---

## Consequences

### Positive

- Anyone can use the repository without reading about one person's machines.
- Machine guidance is reusable: it is written as profiles.

### Negative

- The older text no longer says which machine a remark came from; the reference profiles keep the meaning.
- Until the history is cleaned, earlier commits still contain the data.

---

## Related Decisions

- ADR-004 — Resource Lifecycle and Status Vocabulary (amended)
- ADR-006 — Models Layer (amended)
- ADR-007 — Platform Setup Automation in This Repository (amended)
- ADR-017 — Repository Map (amended)
