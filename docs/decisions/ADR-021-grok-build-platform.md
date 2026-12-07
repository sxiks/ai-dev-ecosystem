# ADR-021 — Grok Build as the Fifth Target Platform

- Status: Accepted
- Date: 2026-12-07
- Decision Makers: Repository Maintainer
- Category: Architecture
- Scope: PLT-005, the fifth compatibility row of every resource file, `scripts/` platform lists, `templates/resources/resource-template.md`, `docs/status/project-status.json`
- Amends: ADR-005 (section 6, platform coverage: "Cursor is added as PLT-005")

---

## Context

During RPT-014 (2026-12-07) the Cursor subagents documentation redirected to docs.grok.com, and the cursor.com product page reads "Cursor is now Grok Build". Press reports date the change to 2026-11-30. Folder names (`.cursor/`), file formats and the documentation gathered under the Cursor name still apply.

---

## Alternatives

1. Keep the name Cursor with a note. Not chosen.
2. Rename the target platform to Grok Build and note that it was Cursor. **Chosen by the maintainer.**

---

## Decision

1. PLT-005 is renamed Grok Build (formerly Cursor); its file becomes `sources/platforms/PLT-005-grok-build.md`.
2. The fifth compatibility row of every resource file, the platform lists of the scripts, the resource template and the status file use "Grok Build".
3. Living documents (concepts, vision, usage guide, setup) use the new name. Reports, reviews, ADR texts and the CHANGELOG keep the name Cursor as history. Evidence texts inside resource files keep the name Cursor where they quote a source that uses it (for example "Cursor plugin marketplace", `.cursor-plugin`).
4. Compatibility values do not change: the platform and its file formats are the same.

---

## Consequences

### Positive

- The name matches the product the maintainer will install.

### Negative

- Older documents say Cursor; PLT-005 explains the link.

---

## Related Decisions

- ADR-005 — Multi-Platform Component Model (amended)
- ADR-019 — Subagent Layer
