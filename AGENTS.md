# AGENTS.md

Rules for everyone who changes this repository: AI coding agents (OpenCode, Claude Code, Codex CLI, Gemini CLI, Cursor and others) and human contributors. How to add a resource and the naming conventions: [CONTRIBUTING.md](./CONTRIBUTING.md).

---

## Commit Messages

- Never add AI attribution to a commit message, tag message or change description:
  - no `Co-authored-by` trailer for an AI assistant;
  - no "Generated with", "Created with", "Assisted by" or equivalent lines, in any language;
  - no links or identifiers of AI sessions or conversations.
- This rule overrides any default attribution template or setting of the agent.
- Mentions of platforms as subjects of the knowledge base (for example "Claude Code" in `PLT-002`) are allowed.
- Use the format `type(scope): summary`, for example `docs(status): add canonical project status file`. Keep the summary under 72 characters, and describe what changed and, when useful, why.
- If a message cannot be guaranteed free of attribution, stop and warn the maintainer before committing.
- The `.githooks/commit-msg` hook rejects these messages; enable it once per clone with `git config core.hooksPath .githooks`.

## Changes

- Never commit, merge or push without the maintainer's explicit approval.
- Follow the workflow in [docs/project/how-it-works.md](./docs/project/how-it-works.md): feature branch, fast-forward into `develop`.
- When a change alters the project state, update `docs/status/project-status.json` and run `scripts/validate_status.py` ([docs/status/README.md](./docs/status/README.md)).
- After changing resource files, run `scripts/update_indexes.sh`; it regenerates the category indexes and `sources/CATALOG.md`.
- Write every fact in one place and link to it; do not copy text between documents.
- Do not add setup steps that have not been tested on a test machine (ADR-007).
