#!/usr/bin/env python3
"""Render agent and subagent files for the target platforms (T-135, ADR-019).

The resource files in sources/agents/ and sources/subagents/ name each
source file (repository, path and reviewed commit), its invocation and its
model tier (ADR-020). This script fetches each source file at the reviewed
commit into a cache outside the repository, then writes one file per
platform into an output folder. Prompts are never stored in this repository
(ADR-019, section 3); the output folder is meant to be reviewed and then
copied to the platform's agent folder.

Platforms rendered today: Claude Code and OpenCode 2. Codex CLI, Gemini CLI
and Grok Build are added when they are installed (T-104, on demand).

Usage:
    python3 scripts/render_agents.py --only SAG-006,SAG-024,AGT-014 --out ~/ai-dev-agents
    python3 scripts/render_agents.py --all --out ~/ai-dev-agents/library
    python3 scripts/render_agents.py --cross-cutting --out ~/ai-dev-agents/global
    python3 scripts/render_agents.py --only SAG-006 --out DIR --dry-run

Output:
    DIR/claude/<name>.md     -> copy to ~/.claude/agents/
    DIR/opencode/<name>.md   -> copy to ~/.config/opencode/agents/

Network: `git clone` of each source repository into the cache
(default ~/.cache/ai-dev-ecosystem/sources). Nothing from a source is run.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("sources/subagents", "sources/agents")

# Model per tier, option C of ADR-020 (T-136 result for OpenCode 2).
# None means the agent inherits the model of the session that launches it.
MODELS = {
    "claude": {"helper": "haiku", "main": "sonnet", "escalation": "opus"},
    "opencode": {
        "helper": "nvidia/nvidia/nemotron-3.5-lightning-30b-a3b",
        "main": None,
        "escalation": "nvidia/nvidia/nemotron-3-ultra-550b-a55b",
    },
}

# Claude Code tool name -> OpenCode 2 permission action.
TOOL_ACTIONS = {
    "Read": ("read", "allow"), "NotebookRead": ("read", "allow"),
    "Grep": ("grep", "allow"), "Glob": ("glob", "allow"), "LS": ("list", "allow"),
    "WebFetch": ("webfetch", "allow"), "WebSearch": ("websearch", "allow"),
    "Bash": ("shell", "ask"),
    "Edit": ("edit", "ask"), "Write": ("edit", "ask"), "MultiEdit": ("edit", "ask"),
    "NotebookEdit": ("edit", "ask"),
}
WRITE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
READ_ONLY_DEFAULT = ["read", "grep", "glob", "list"]
# Explorers and reviewers are read-only (ADR-019, section 4) when the source has no `tools` field.
READ_ONLY_CATEGORIES = ("exploration", "research", "review", "planning")
# Built-in agent names of the platforms that a rendered file must not replace.
RESERVED = {"build", "plan", "general", "explore", "compaction", "title", "summary",
            "general-purpose", "claude", "statusline-setup", "claude-code-guide", "web-fetch"}

# Project adaptations required by the resource files (ADR-019 keeps the source prompt; the
# adaptation is appended as a separate, marked section).
ADAPTATIONS = {
    "AGT-014": ("This project uses Python tools: run `pip-audit` or `osv-scanner scan source -r .` instead of "
                "`npm audit`, `gitleaks dir .` for secrets and `semgrep` for code patterns."),
    "SAG-022": ("This project uses Python tools: for build and type errors run `ruff check`, `pyright` and "
                "`pytest`; use the npm and `tsc` commands only in Node.js projects."),
}

REPO_RE = re.compile(r"^\| Repository \| (https://github\.com/[^ ]+) — `([^`]+)` \(reviewed at `([0-9a-f]+)`\) \|", re.MULTILINE)
TIER_RE = re.compile(r"^\| Model assignment \| C: (helper|main|escalation)", re.MULTILINE)
INVOCATION_RE = re.compile(r"^\| Invocation \| (subagent|both|agent)", re.MULTILINE)
CATEGORY_RE = re.compile(r"^\| Category \| ([^|]+) \|", re.MULTILINE)
LICENSE_RE = re.compile(r"License: (.+?)(?:\.(?:\s|$)| \(|,|$)", re.MULTILINE)


def set_root(path: Path) -> None:
    global ROOT
    if not (path / "sources/subagents").is_dir():
        fail(f"{path} is not the ai-dev-ecosystem repository")
    ROOT = path


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def load_records(ids: list[str] | None) -> list[dict]:
    records = []
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).glob("*.md")):
            if path.name == "README.md":
                continue
            rid = path.name.split("-")[0] + "-" + path.name.split("-")[1]
            if ids is not None and rid not in ids:
                continue
            text = path.read_text(encoding="utf-8")
            decision = re.search(r"^decision: (\S+)", text, re.MULTILINE)
            repo, tier = REPO_RE.search(text), TIER_RE.search(text)
            if not repo or not tier:
                print(f"[SKIP] {rid}: no GitHub source file or no model tier in {path.name}")
                continue
            inv = INVOCATION_RE.search(text)
            cat = CATEGORY_RE.search(text)
            lic = LICENSE_RE.search(text)
            records.append({
                "id": rid, "file": path.name, "slug": path.stem[len(rid) + 1:],
                "decision": decision.group(1) if decision else "",
                "url": repo.group(1), "src_path": repo.group(2), "commit": repo.group(3),
                "tier": tier.group(1),
                "invocation": inv.group(1) if inv else "subagent",
                "category": cat.group(1).strip() if cat else "",
                "license": lic.group(1).strip() if lic else "see source",
            })
    if ids is not None:
        missing = sorted(set(ids) - {r["id"] for r in records})
        if missing:
            fail("not rendered: " + ", ".join(missing))
    return [r for r in records if r["decision"] in ("adopted", "selective")]


def fetch(record: dict, cache: Path) -> str:
    owner_repo = record["url"].removeprefix("https://github.com/")
    dest = cache / owner_repo.replace("/", "__")
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout", record["url"], str(dest)], check=True)
    out = subprocess.run(["git", "-C", str(dest), "show", f"{record['commit']}:{record['src_path']}"],
                         capture_output=True, text=True, check=False)
    if out.returncode != 0:
        fail(f"{record['id']}: {record['src_path']} not found at {record['commit']} in {record['url']}")
    return out.stdout


def split_front_matter(text: str) -> tuple[dict, list[str], str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.index("\n---", 4)
    lines = text[4:end].splitlines()
    body = text[end + 4:].lstrip("\n")
    fields = {}
    for line in lines:
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields, lines, body


def is_read_only(fields: dict, record: dict) -> bool:
    if "tools" in fields:
        tools = {t.strip() for t in fields["tools"].split(",") if t.strip()}
        return not (tools & WRITE_TOOLS)
    category = record["category"].lower()
    return any(word in category for word in READ_ONLY_CATEGORIES)


def quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_claude(record: dict, lines: list[str], body: str) -> str:
    model = MODELS["claude"][record["tier"]]
    out, has_model = [], False
    for line in lines:
        if line.startswith("name:"):
            out.append(f"name: {record['slug']}")
        elif line.startswith("model:"):
            out.append(f"model: {model}")
            has_model = True
        else:
            out.append(line)
    if not has_model:
        out.append(f"model: {model}")
    note = (f"# Rendered by ai-dev-ecosystem scripts/render_agents.py from {record['id']}: "
            f"{record['url']} {record['src_path']} at {record['commit']} (license: {record['license']}).")
    return "---\n" + note + "\n" + "\n".join(out) + "\n---\n\n" + body


def render_opencode(record: dict, fields: dict, body: str, read_only: bool) -> str:
    out = ["---"]
    out.append(f"# Rendered by ai-dev-ecosystem scripts/render_agents.py from {record['id']}: "
               f"{record['url']} {record['src_path']} at {record['commit']} (license: {record['license']}).")
    out.append(f"description: {quote(fields.get('description', record['id']))}")
    out.append("mode: " + ("all" if record["invocation"] == "both" else "subagent"))
    model = MODELS["opencode"][record["tier"]]
    if model:
        out.append(f"model: {model}")
    rules = [("*", "deny")]
    if "tools" in fields:
        for tool in [t.strip() for t in fields["tools"].split(",") if t.strip()]:
            if tool in TOOL_ACTIONS:
                action, effect = TOOL_ACTIONS[tool]
                if (action, effect) not in rules:
                    rules.append((action, effect))
    else:
        rules += [(a, "allow") for a in READ_ONLY_DEFAULT]
        if not read_only:
            rules += [("edit", "ask"), ("shell", "ask")]
    out.append("permissions:")
    for action, effect in rules:
        out.append(f'  - action: "{action}"')
        out.append('    resource: "*"')
        out.append(f"    effect: {effect}")
    out.append("---")
    return "\n".join(out) + "\n\n" + body


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--only", help="comma-separated resource IDs, e.g. SAG-006,AGT-014")
    group.add_argument("--all", action="store_true", help="every adopted or selective agent and subagent")
    group.add_argument("--cross-cutting", action="store_true",
                       help="cross-cutting subagents only (the set installed globally; domain agents are activated per project, ADR-023)")
    parser.add_argument("--out", required=True, help="output folder (outside the repository)")
    parser.add_argument("--cache", default=str(Path.home() / ".cache/ai-dev-ecosystem/sources"))
    parser.add_argument("--dry-run", action="store_true", help="list what would be written")
    parser.add_argument("--repo", default=str(ROOT), help="repository to read the resource files from (default: this script's repository)")
    args = parser.parse_args()
    set_root(Path(args.repo).expanduser().resolve())

    out_dir = Path(args.out).expanduser().resolve()
    if out_dir == ROOT or ROOT in out_dir.parents:
        fail("the output folder must be outside the repository (ADR-019: prompts are not stored here)")
    ids = [i.strip() for i in args.only.split(",") if i.strip()] if args.only else None
    records = load_records(ids)
    if args.cross_cutting:
        records = [r for r in records if r["id"].startswith("SAG-") and "Domain: Cross-cutting" in r["category"]]
    if not records:
        fail("nothing to render")

    seen = {}
    for record in records:
        text = fetch(record, Path(args.cache).expanduser())
        parsed = split_front_matter(text)
        if parsed is None:
            print(f"[SKIP] {record['id']}: the source file has no front matter, so it is not a platform agent file")
            continue
        fields, lines, body = parsed
        name = record["slug"]
        if name in seen:
            fail(f"{record['id']} and {seen[name]} both render as '{name}'")
        seen[name] = record["id"]
        read_only = is_read_only(fields, record)
        if name in RESERVED:
            fail(f"{record['id']} renders as '{name}', a built-in agent name")
        if record["id"] in ADAPTATIONS:
            body = body.rstrip("\n") + "\n\n## Project adaptation (ai-dev-ecosystem)\n\n" + ADAPTATIONS[record["id"]] + "\n"
        targets = {
            out_dir / "claude" / f"{name}.md": render_claude(record, lines, body),
            out_dir / "opencode" / f"{name}.md": render_opencode(record, fields, body, read_only),
        }
        label = f"{record['id']} -> {name} (tier {record['tier']}, {'read-only' if read_only else 'can edit'}, {record['invocation']})"
        print(("[DRY] " if args.dry_run else "[ OK ] ") + label)
        if args.dry_run:
            continue
        for path, content in targets.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if not args.dry_run:
        print(f"Written to {out_dir}/claude and {out_dir}/opencode. Review them before copying.")


if __name__ == "__main__":
    main()
