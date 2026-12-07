#!/usr/bin/env python3
"""Create resource files from an approved selection.

Implements the resource-file step of the phase research flow
(docs/project/automation-flows.md). It writes new files in the At a Glance
layout of templates/resources/resource-template.md, refuses to overwrite an
existing file, writes nothing when any entry fails
its checks and never commits. Run scripts/update_indexes.sh afterwards.

Usage:
    python3 scripts/new_resource.py selection.json            # write the files
    python3 scripts/new_resource.py selection.json --dry-run  # only list them

The selection is a JSON list. Each entry:

    {
      "id": "UTL-018", "slug": "example", "title": "Example",
      "kind": "component", "research_status": "reviewed", "decision": "adopted",
      "evidence": ["research/reports/RPT-005-engineering-utilities.md"],
      "summary": "One sentence.",
      "category": "Utilities · Command-line check · Domain: Backend",
      "priority": "Medium",
      "repository": "https://github.com/owner/repo (reviewed at `abc1234`)",
      "documentation": "https://example.org/docs",
      "related_adrs": "ADR-015",
      "invocation": "subagent",                         # optional (ADR-019)
      "model_assignment": "C: helper · B: search",      # optional (ADR-020)
      "last_review": "2026-12-03",
      "compatibility": {"OpenCode": ["Fully Compatible", "Documented, not tested: ...", "—"], ...},
      "features": ["..."], "limitations": ["..."], "notes": "License: MIT."
    }

Every platform of ADR-005 must have a compatibility row. An adopted or
selective resource cannot be "Not Verified" on any platform.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = ["OpenCode", "Claude Code", "Codex CLI", "Gemini CLI", "Grok Build"]
FOLDERS = {"PLT": "platforms", "ECO": "ecosystems", "AGT": "agents", "SAG": "subagents", "SKL": "skills", "PLG": "plugins",
           "MOD": "mods", "MCP": "mcps", "LSP": "lsps", "UTL": "utilities", "WKF": "workflows",
           "MET": "methodologies", "REF": "references", "PRM": "prompts", "MDL": "models"}
SCALE = {"Native", "Fully Compatible", "Adaptable", "Partially Compatible", "Platform-Specific",
         "Unsupported", "Not Verified"}
DECISIONS = {"candidate", "adopted", "selective", "reference", "rejected", "superseded"}
OPTIONAL_ROWS = [("invocation", "Invocation"), ("model_assignment", "Model assignment")]
REQUIRED = ["id", "slug", "title", "decision", "summary", "category", "repository", "compatibility"]


def check(entry):
    missing = [k for k in REQUIRED if not entry.get(k)]
    if missing:
        return f"missing {', '.join(missing)}"
    if not re.fullmatch(r"[A-Z]{3}-\d{3}", entry["id"]) or entry["id"][:3] not in FOLDERS:
        return "id must be PREFIX-NNN with a prefix of docs/project/concepts.md"
    if not re.fullmatch(r"[a-z0-9-]+", entry["slug"]):
        return "slug must use lower-case letters, digits and hyphens"
    if entry["decision"] not in DECISIONS:
        return f"decision '{entry['decision']}' is not an ADR-004 decision"
    for platform in PLATFORMS:
        row = entry["compatibility"].get(platform)
        if not row or len(row) != 3 or row[0] not in SCALE:
            return f"compatibility row for {platform} missing or outside the ADR-005 scale"
        if row[0] == "Not Verified" and entry["decision"] in {"adopted", "selective"}:
            return f"{platform} is Not Verified on an {entry['decision']} resource"
    return None


def render(e):
    evidence = ", ".join(e.get("evidence", [])) or ""
    rows = "\n".join(f"| {p} | {e['compatibility'][p][0]} | {e['compatibility'][p][1]} | {e['compatibility'][p][2]} |"
                     for p in PLATFORMS)
    details = ["## Key Features", *[f"- {x}" for x in e.get("features", [])], "",
               "## Limitations", *[f"- {x}" for x in e.get("limitations", [])], ""]
    if e.get("related"):
        details += ["## Related Resources", e["related"], ""]
    details += ["## Notes", e.get("notes", ""), ""]
    extra = "".join(f"| {label} | {e[key]} |\n" for key, label in OPTIONAL_ROWS if e.get(key))
    return f"""---
id: {e['id']}
kind: {e.get('kind', 'component')}
research_status: {e.get('research_status', 'reviewed')}
decision: {e['decision']}
environment: {e.get('environment', 'unknown')}
evidence: [{evidence}]
---

# {e['title']}

## Summary
{e['summary']}

## At a Glance

| | |
|---|---|
| Category | {e['category']} |
| Priority | {e.get('priority', 'Medium')} |
| Repository | {e['repository']} |
| Documentation | {e.get('documentation', '—')} |
| Related ADRs | {e.get('related_adrs', '—')} |
{extra}| Last review | {e.get('last_review', '—')} |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
{rows}

<details>
<summary>Details</summary>

""" + "\n".join(details) + "</details>\n"


def main(args):
    if not args or args[0].startswith("-"):
        print(__doc__)
        return 2
    dry = "--dry-run" in args
    entries = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    planned, errors = [], 0
    for e in entries:
        problem = check(e)
        path = ROOT / "sources" / FOLDERS.get(e.get("id", "")[:3], "?") / f"{e.get('id')}-{e.get('slug')}.md"
        existing = list(path.parent.glob(f"{e.get('id')}-*.md")) if path.parent.exists() else []
        if not problem and existing:
            problem = f"{existing[0].relative_to(ROOT)} already exists"
        if not problem and any(path == p for p, _ in planned):
            problem = "repeated in the selection"
        if problem:
            print(f"[FAIL] {e.get('id', '?')}: {problem}")
            errors += 1
        else:
            planned.append((path, e))
    if errors:
        print(f"[FAIL] {errors} problem(s): nothing written")
        return 1
    for path, e in planned:
        if dry:
            print(f"[DRY ] {path.relative_to(ROOT)}")
        else:
            path.write_text(render(e), encoding="utf-8")
            print(f"[ OK ] {path.relative_to(ROOT)}")
    if not dry:
        print("Next: bash scripts/update_indexes.sh && python3 scripts/validate_status.py")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
