# RPT-009 — Documentation Tools

**Phase 7, Iteration 3 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** agents, skills and utilities that organize and write documentation, requested by the maintainer on 2026-12-04, plus the documentation-related resources already in the catalog. The final consolidation becomes Iteration 4.

**Research date:** 2026-12-04

---

## 1. Method

Shallow clones with `scripts/intake_check.py --clone` of the new sources and reading of the relevant skills, agents and scripts; ECC (`4adeee6`) and wshobson/agents (`e66c24f`) from earlier clones. Nothing was installed or tested (T-104).

## 2. Already in the Catalog

| Resource | Use for documentation |
|----------|-----------------------|
| PLG-019 CLAUDE.md Management (adopted) | Maintains the agent instruction files |
| MOD-019 md-preview (adopted) | Renders the Markdown the agent edits |
| UTL-001 MarkItDown (adopted) | Converts PDF and Office files to Markdown |
| MET-004 OpenSpec (selective) | Living specifications |
| MCP-006 Context7, MCP-027 OpenAI Docs MCP, SKL-055 OpenAI Docs skill | Read existing documentation; they do not write |
| AGT-006 Doc Master (reference) | The maintainer's own OpenCode agent |
| `scripts/check_links.py` | Checks the repository's links |

None of them writes or organizes documentation.

## 3. Findings

| Source | License · last commit | Findings |
|--------|-----------------------|----------|
| ECC `docs-governance` and `living-docs-governance` | MIT · 2026-11-19 | Governance skills: roles (constitution, map, status, history) for existing documents, and a read-only audit of links, ADR indexes and evidence references (`scripts/audit-docs.py`) |
| ECC `doc-updater` agent | MIT | Updates READMEs, guides and codemaps; declared for proactive use, with write tools |
| `obra/the-elements-of-style` (`05fc4f0`) | Public domain (declared in `plugin.json`) · 2026-08-12 | Strunk's rules as one skill; packaged for Claude Code, OpenCode, Codex, Gemini CLI and Cursor |
| wshobson `avoid-ai-writing` | MIT · 2026-12-02 | Audits and rewrites machine-sounding prose; pattern catalog and profiles |
| wshobson `documentation-generation` | MIT | Agents `docs-architect`, `mermaid-expert`, `api-documenter` (OpenAPI), `tutorial-engineer`, `reference-builder`; skills `architecture-decision-records`, `changelog-automation` (Keep a Changelog, Conventional Commits), `openapi-spec-generation` |
| `blader/humanizer` (`a32f244`) | MIT · 2026-11-19 | Same purpose as `avoid-ai-writing` |
| Anthropic `skills/doc-coauthoring` (`c82f95b`) | No license file in the folder or at the root | Guided co-authoring workflow |
| Vale (`errata-ai/vale`, `659b762`) | MIT · 2026-12-02 | Prose linter with style packages; one Go binary |
| markdownlint-cli2 (`DavidAnson/markdownlint-cli2`, `d4df4ce`) | MIT · 2026-11-19 | Markdown linter |

## 4. Notes for the Architecture Review

1. Organizing: the two ECC governance skills match the repository's zero-duplication rule.
2. Writing: Strunk's rules plus an AI-pattern audit, and two skills for the ADR and changelog practice.
3. Checks: Vale and markdownlint-cli2 extend the command-line checks of ADR-015 to documentation.

## 5. Sources Consulted

Repositories at the commits listed above.
