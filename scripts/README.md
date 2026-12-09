# Scripts

Automation layer of the repository. Today the scripts manage this repository's own structure, indexes and status. The setup automation of the target platforms and adopted components also lives here (ADR-007, ADR-024; T-125, Phase 8 of the roadmap): today only its read-only check.

---

## Overview

| Script | Purpose |
|--------|---------|
| `bootstrap.sh` | Checks dependencies and creates the base directories and files of the repository. |
| `update_indexes.sh` | Regenerates the `README.md` index table of every `sources/` category and the catalog (`sources/CATALOG.md`). |
| `build_catalog.py` | Builds the resource catalog: `sources/CATALOG.md`, and on request a local interactive `build/catalog.html`. |
| `validate_status.py` | Checks `docs/status/project-status.json` against the repository, and that no adopted or selective resource is "Not Verified" on a platform. |
| `check_links.py` | Checks that every relative link and heading anchor of the Markdown files resolves. |
| `intake_check.py` | Source intake flow: cleans links, finds sources already recorded and, with `--clone DIR` (outside the repository), records license, last commit, scripts, network calls and platform packaging. Never runs code from a source. |
| `new_resource.py` | Phase research flow: writes resource files from an approved selection (JSON) in the template layout; refuses to overwrite and rejects "Not Verified" on adopted resources. |
| `render_agents.py` | Agent renderings (T-135, ADR-019): reads the source file, commit and model tier of each adopted or selective AGT and SAG record, fetches the source file at that commit into a cache outside the repository and writes Claude Code and OpenCode 2 files into an output folder for review. File names come from the resource file names; explorers and reviewers without a `tools` field are rendered read-only; required project adaptations are appended as a marked section. Prompts are never written into the repository. |
| `ai_dev_setup.py` | Setup installer (T-125, ADR-024), Python standard library only, 3.11 or later. `check --machine <profile>` reads `setup/manifest.toml` and reports each tested component as OK, MISSING, DIFFERS, UNKNOWN or SKIPPED; it changes nothing and never prints secret values or hidden command output. `install <step> --machine <profile>` runs one install step: a preview without `--apply`; with `--apply` a confirmation, a backup of every replaced file under `~/.cache/ai-dev-ecosystem/backups/`, and no deletions. Steps today: `agents` (the global agents, rendered with `render_agents.py`). |

The shell scripts resolve every path from `scripts/lib/constants.sh` (`ROOT_DIR`) and `validate_status.py` resolves it from its own location, so all of them can be run from any working directory.

---

## Usage

```bash
./scripts/bootstrap.sh
./scripts/update_indexes.sh
./scripts/validate_status.py
python3 scripts/build_catalog.py --html   # local catalog: open build/catalog.html in a browser
python3 scripts/check_links.py
python3 scripts/intake_check.py --clone /tmp/intake URL [URL ...]
python3 scripts/new_resource.py selection.json --dry-run
python3 scripts/render_agents.py --all --out ~/ai-dev-agents/library          # every agent and subagent, for review
python3 scripts/render_agents.py --cross-cutting --out ~/ai-dev-agents/global  # the set installed globally
python3 scripts/ai_dev_setup.py check --machine light-laptop                   # read-only setup check
python3 scripts/ai_dev_setup.py install agents --machine light-laptop          # preview; add --apply to write
```

The two flow scripts follow `docs/project/automation-flows.md`: they write nothing to Git, and their results are reviewed before any patch.

### `bootstrap.sh`

Runs, in order:

1. `print_header` — prints the banner.
2. `check_dependencies` — reports whether `git`, `python3`, `tree`, `curl`, `wget` and `jq` are installed. Missing tools produce a warning; the script does not install anything.
3. `create_missing_directories` — creates, under `ROOT_DIR`: `docs/` (`project`, `setup`, `decisions`, `reviews`, `status`), `research/` (`reports`, `archives`), `sources/`, `templates/`, `scripts/lib/`, `archive/` and `assets/images/`. Empty directories are not tracked by Git.
4. `create_missing_files` — creates empty `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE` and `.gitignore` under `ROOT_DIR` if they are missing. Existing files are not modified.
5. `initialize_gitignore` — writes the default `.gitignore` only when the file is missing or empty. A non-empty `.gitignore` is left unchanged.
6. `print_summary` — prints the completion message.

The script is safe to re-run.

### `update_indexes.sh`

1. Validates that `sources/`, `docs/` and `templates/` exist (exits with an error otherwise).
2. Discovers every category directory under `sources/`.
3. For each category, reads every `*.md` file except `README.md`:
   - **ID**: the first two dash-separated fields of the file name (`AGT-001-planner-agent.md` → `AGT-001`).
   - **Resource**: the first `# ` heading.
   - **Summary**: the first non-empty line under `## Summary` (`—` if absent).
4. Overwrites `sources/<category>/README.md` with the generated table.
5. Runs `build_catalog.py --markdown` to rebuild `sources/CATALOG.md`.

Only `sources/*/README.md` and `sources/CATALOG.md` are generated. Every other document, including this one, is maintained manually.

### `build_catalog.py`

Requires `python3` (standard library only). It reads the front matter, Summary, At a Glance (Category, with the domains) and Platform Compatibility of every resource file, and writes:

- `--markdown`: `sources/CATALOG.md` — decisions per layer, coverage by domain, platform compatibility of adopted resources, other resources, and the rules that apply to every resource;
- `--html`: `build/catalog.html` — a single local page with search, filters (layer, domain, decision, platform) and the evidence of every value. `build/` is ignored by Git and the page is never published;
- `--json FILE`: the same data as JSON.

### `validate_status.py`

Requires `python3` (standard library only) and `git`. It checks that `docs/status/project-status.json`:

1. Has every top-level key and uses the vocabularies of `docs/status/README.md`.
2. References commits that exist, and that `based_on_commit` is an ancestor of `HEAD`; its `release` version and date appear as a section of `CHANGELOG.md`.
3. Lists the phases, names and report files of `research/research-roadmap.md`, and marks a report as present only if it exists.
4. Lists every ADR of `docs/decisions/` with its title, status and date.
5. Records resolved discrepancies with a commit or with evidence.
6. Matches the resource counts computed from the front matter of `sources/<category>/*.md`.

It prints `[ OK ]` and exits with 0, or prints each problem with `[FAIL]` and exits with 1. It does not modify any file.

---

## Library modules (`scripts/lib/`)

| Module | Provides |
|--------|----------|
| `constants.sh` | `LIB_DIR`, `SCRIPTS_DIR`, `ROOT_DIR`, `SOURCES_DIR`, `DOCS_DIR`, `TEMPLATES_DIR`, `ASSETS_DIR`, `ARCHIVE_DIR`, `SCRIPT_NAME`. Guarded by `__CONSTANTS_LOADED` so it is loaded once. |
| `logging.sh` | `log_info`, `log_success`, `log_warning`, `log_error`, `log_title`, `die`. |
| `utils.sh` | `print_header`, `print_summary`. |
| `dependencies.sh` | `check_dependencies`. |
| `filesystem.sh` | `create_missing_directories`, `create_missing_files`. |
| `git.sh` | `initialize_gitignore`. |

`update_indexes.sh` loads only `constants.sh` and `logging.sh`; `bootstrap.sh` loads all modules.

---

## Notes

- The shell scripts use `set -Eeuo pipefail` and need `bash`.
- The Phase 2 extraction prompt previously pasted into this file is archived in `research/archives/phase-2-agents-extraction-prompt.md`.
