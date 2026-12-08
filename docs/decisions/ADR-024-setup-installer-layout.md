# ADR-024 — Setup Installer Layout and Manifest

- Status: Accepted
- Date: 2026-12-08
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: `scripts/ai_dev_setup.py`, `scripts/setup/` (T-125), `docs/setup/`
- Amends: ADR-007 section 5 (layout, manifest format and order of implementation)

---

## Context

ADR-007 places the setup automation in this repository and sets its safety rules, but leaves the directory layout, the manifest format and the order of implementation for the start of T-125. On 2026-12-08 the steps of the base profile had been run by hand and recorded on both reference machine profiles: OpenCode 2 and Claude Code (PLT-001, PLT-002), Superpowers, Understand Anything, Engram with Git Sync, MOD-001 CC Safety Net, shell permission rules, the model tiers of ADR-020 and the global agents rendered by `scripts/render_agents.py` (T-127, T-104 rounds 1 and 2, T-135). The user configuration files of both platforms already exist on those machines, so the installer meets configuration it did not write.

---

## Alternatives

Language:

1. Bash. Rejected: merging JSON configuration needs `jq` and is fragile.
2. Bash for installing and Python for configuration. Rejected: two pieces to maintain.
3. Python with the standard library only, like the existing scripts. **Chosen.**

Manifest format:

1. JSON, like the status file. Rejected: no comments.
2. YAML. Rejected: Python needs a third-party library to read it.
3. TOML, read with the standard library (`tomllib`). **Chosen.**

First version:

1. Every tested step at once. Rejected: hard to review.
2. Checks plus the global agent install. Rejected: the check has to exist first.
3. Checks only; install steps are added one at a time afterwards. **Chosen.**

---

## Decision

### 1. Layout

- `scripts/ai_dev_setup.py`: the installer, standard library only, Python 3.11 or later.
- `scripts/setup/manifest.toml`: the components it knows.
- `scripts/setup/adapters/`: adapter files of ADR-005 and ADR-007 section 4, added when a step needs one.

No new top-level folder: `scripts/` already holds the setup automation (README, Repository Layout).

### 2. Manifest

One `[[component]]` table per component, with:

- `id`: the resource file in `sources/` (for example `PLT-001`, `MOD-001`), so every component traces to its evidence.
- `kind`: `platform`, `cli-tool`, `plugin`, `mcp-server`, `config`, `agents` or `local-model`.
- `platforms`: the target platforms it applies to.
- `machine`: the reference machine profiles of `docs/setup/requirements.md` it applies to.
- `check`: how its presence is detected (a command and the expected output, or a file and the entries it must contain).
- `tested`: the resource file section that records the manual run.

A component without a `tested` value is not added (ADR-007 section 2).

### 3. First version: `check`

`python3 scripts/ai_dev_setup.py check --machine <profile>` reads the manifest and reports each component as `OK`, `MISSING`, `DIFFERS`, `UNKNOWN` (the check could not run) or `SKIPPED` (not for that machine profile). It changes nothing. Exit code 0 when every applicable component is `OK`, 1 otherwise, 2 on an error of the script or the manifest.

### 4. Configuration files

- Configuration checks compare a subset: the entries the manifest lists must be present; other entries are left alone and not reported.
- Values of fields whose name contains `key`, `token`, `secret`, `password` or `env` are never printed.
- Later install steps merge entries into existing files, never replace them: a backup first, the difference shown, and confirmation before writing (ADR-007 section 3).

### 5. Personal values

The manifest holds no personal data (ADR-022): no repository URLs, machine names or credentials. A check that depends on a personal value, such as the Engram sync repository, reports only whether it is configured.

### 6. Order of implementation

After `check`, one install step per change, lowest risk first: global agents, command-line tools through Homebrew, plugins, permission rules and model tiers merged into the configuration, the platforms themselves, and the local model of the GPU workstation profile. Each step keeps a preview mode (ADR-007 section 3).

---

## Consequences

### Positive

- One manifest shows what the setup covers and where each step was tested.
- The check can be run at any time to see how far a machine is from the documented setup, before anything is installed.

### Negative

- The manifest has to follow every change in a resource file's tested steps.
- Python 3.11 or later becomes a requirement of the setup.

---

## Related Decisions

- ADR-005 — Multi-Platform Component Model
- ADR-007 — Platform Setup Automation in This Repository (amended by this ADR)
- ADR-019 — Subagent Layer
- ADR-020 — Model Assignment by Provider
- ADR-022 — Public Project Scope: No Personal Environment Data
