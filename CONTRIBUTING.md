# Contributing

How to add or change a resource, and the conventions of the repository. Commit and change rules for every contributor: [AGENTS.md](./AGENTS.md).

---

## Before Adding a Resource

Every resource must provide long-term value; quality over quantity. Check that:

- the project is active and maintained;
- documentation exists and the source is trustworthy;
- the license is compatible (rules per layer in ADR-008, ADR-010 and ADR-011);
- it is not already recorded (search `sources/CATALOG.md`).

New sources are first listed in `research/research-sources.md` and researched in their phase ([docs/project/how-it-works.md](./docs/project/how-it-works.md)).

## Resource Files

- One file per resource in `sources/<layer>/`, named `<ID>-<name>.md`. Layers and ID prefixes: [docs/project/concepts.md](./docs/project/concepts.md).
- Start from [templates/resources/resource-template.md](./templates/resources/resource-template.md):
  - YAML front matter with the lifecycle fields of ADR-004 (`id`, `kind`, `research_status`, `decision`, `environment`, `evidence`);
  - title, Summary (one sentence) and the At a Glance table, including the domains of ADR-009 in Category;
  - Platform Compatibility with the values and evidence rules of ADR-005;
  - everything else inside the Details block.
- Write only what is specific to the resource. Rules that apply to every resource are listed once in `sources/CATALOG.md` (Rules for Every Resource).
- Adopted and selective resources need a documented compatibility value on every platform; "Not Verified" is allowed only for other decisions (`scripts/validate_status.py` checks it).
- Resource files from an approved selection can be written with `scripts/new_resource.py`.
- Run `scripts/update_indexes.sh` afterwards: it rebuilds the category indexes and the catalog. Never edit `sources/*/README.md` or `sources/CATALOG.md` by hand. Then run `scripts/validate_status.py` and `scripts/check_links.py`.

## Decisions

Permanent decisions are ADRs in `docs/decisions/`, written from [templates/decisions/adr-template.md](./templates/decisions/adr-template.md). An ADR that changes an earlier one adds an "Amended by" line to it and keeps its text.

## Conventions

| Item | Rule |
|------|------|
| Language | English for every file in the repository |
| File names | kebab-case (`how-it-works.md`); resource files `<ID>-<name>.md` |
| Directory names | lowercase |
| Markdown | ATX headings (`#`); one sentence per Summary |
| Dates | `YYYY-MM-DD`, taken from the repository; never estimated |
| Unknown values | Written as unknown or `null`; never guessed |

## Pull Request Checklist

- Resource classified in the right layer, with its domains.
- No duplicate resource and no text copied from another document.
- Front matter and evidence complete; links verified.
- Indexes and catalog regenerated; `scripts/validate_status.py` passes when the status changed.
