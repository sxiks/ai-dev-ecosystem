# ADR-007 — Platform Setup Automation in This Repository

- Status: Accepted
- Date: 2026-12-02
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `scripts/`, adapter files, `docs/decisions/ADR-005-multi-platform-component-model.md`
- Amends: ADR-005 (location of platform setup and adapter files)
- Amended by: ADR-017 (repository map, 2026-12-06)
- Amended by: ADR-022 (2026-12-07): no personal machine data; the system setup stays outside this project.
- Amended by: ADR-024 (2026-12-08): layout, manifest format and order of implementation.

---

## Context

The desired end state of the project is a simple setup: `git clone`, one bootstrap, and a ready-to-use AI development environment (`research/research-context.md` · Desired End State).

Until now that setup was assigned to `ai-workspace`, a planned repository that does not exist yet (ADR-005; `research/research-context.md` v1.1; `research/research-environment.md` v1.1). This repository only documented platforms, and `scripts/bootstrap.sh` only creates this repository's own structure.

On 2026-12-02 the maintainer decided that the setup automation lives in this repository, so that everything the project documents and adopts can be set up from one place. `ai-workspace` will have a different purpose, not defined yet. The system setup (outside this project) keeps its own purpose: operating system, dotfiles and packages.

The manual setup steps of each environment are kept outside the repository, in the project dashboard (`research/research-sources.md` · Guides; T-123). None of them has been tested on a test machine yet.

---

## Alternatives

1. Keep the setup in `ai-workspace`. Rejected by the maintainer: that repository will have another purpose.
2. Put the setup in the operating system and dotfiles setup. Rejected: that setup covers the operating system and dotfiles, not AI platforms.
3. Host the setup automation in this repository, next to the decisions it applies. **Chosen.**

---

## Decision

### 1. Scope

This repository hosts the automation that installs and configures the target platforms (ADR-005) and the components adopted in this repository. Operating system packages and dotfiles remain outside this project (system setup); the automation only checks them as prerequisites.

### 2. What enters the automation

- Only platforms and components with an accepted decision to adopt them (an ADR, or `decision: adopted` under ADR-004).
- Every step comes from official documentation recorded in the corresponding resource file.
- A step is automated only after it has been run manually at least once on a test machine and the result has been recorded (T-123). Documented is not tested (ADR-005).

### 3. Safety rules

- Scripts run only when the maintainer runs them. Nothing runs automatically.
- Every script can show the actions it would take without executing them.
- Scripts are idempotent: running them again does not duplicate or break a working setup.
- Scripts never store, print or commit credentials. Sign-in uses each platform's own interactive flow.
- Destructive actions (uninstalling, overwriting configuration) require explicit confirmation.

### 4. Adapter files

The platform adapter files defined in ADR-005 are stored in this repository, next to the automation that installs them. This replaces the "Where it lives" value of the Platform adapter layer and alternative 3 of ADR-005. The rest of ADR-005 is unchanged.

### 5. Layout and implementation

The directory layout, the format of the component manifest and the order of implementation are defined when the work starts (T-125). Until then `scripts/bootstrap.sh` keeps its current role. Defined in ADR-024 (2026-12-08).

### 6. Guides

Prose setup guides remain outside the repository (`research/research-sources.md` · Guides). The repository keeps the automation and the component data it uses.

---

## Consequences

### Positive

- One repository to set up the whole project, as the end state requires.
- The automation applies the decisions recorded here directly, without a second repository to keep in sync.

### Negative

- The repository grows from knowledge and decisions to knowledge, decisions and setup code.
- The automation can only cover what has been tested, so it depends on T-123 and T-104 progressing first.

---

## Related Decisions

- ADR-004 — Resource Lifecycle and Status Vocabulary
- ADR-005 — Multi-Platform Component Model (amended by this ADR)
