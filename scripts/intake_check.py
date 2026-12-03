#!/usr/bin/env python3
"""Source intake: clean links, find duplicates and gather repository facts.

Implements the automated steps of the source intake flow
(docs/project/automation-flows.md). It never runs code from a source, never
writes to this repository and never commits.

Usage:
    python3 scripts/intake_check.py URL [URL ...]
    python3 scripts/intake_check.py --file links.txt
    python3 scripts/intake_check.py --clone /tmp/intake URL [...]   # also clone and inspect
    python3 scripts/intake_check.py --json ...                        # JSON instead of Markdown

--clone makes shallow clones of GitHub repositories into the given directory,
which must be outside this repository, and records: license file and its first
line, last commit, number of files, bundled scripts, lines that look like
network calls, and the platform packaging found (Claude Code, OpenCode, Codex,
Gemini CLI, Cursor, Agent Skills).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
TRACKING = re.compile(r"^(utm_.*|fbclid|gclid|mcp_token|token|igshid|si|ref|ref_src|mc_cid|mc_eid)$", re.I)
NETWORK = re.compile(r"\b(curl|wget)\s|fetch\(|requests\.(get|post)|urllib\.request|axios\.|http\.request|XMLHttpRequest")
SCRIPT_SUFFIXES = {".sh", ".py", ".js", ".mjs", ".cjs", ".ts", ".ps1"}
PACKAGING = {
    "Claude Code plugin": ".claude-plugin",
    "OpenCode": ".opencode",
    "Codex plugin": ".codex-plugin",
    "Codex": ".codex",
    "Gemini CLI extension": "gemini-extension.json",
    "Cursor plugin": ".cursor-plugin",
    "Cursor": ".cursor",
}


def clean(url):
    """Drop tracking and token parameters and the fragment; normalise GitHub URLs."""
    parts = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not TRACKING.match(k)]
    path = parts.path.rstrip("/")
    if parts.netloc.lower() in {"github.com", "www.github.com"}:
        path = "/".join(path.split("/")[:3])
        if path.endswith(".git"):
            path = path[:-4]
    return urlunsplit((parts.scheme or "https", parts.netloc.lower(), path, urlencode(query), ""))


def known_locations(url):
    """Files of research-sources.md and sources/ that already mention the URL."""
    needle = url.lower().replace("https://", "").replace("http://", "")
    hits = []
    for path in [ROOT / "research" / "research-sources.md", *sorted((ROOT / "sources").glob("*/*.md"))]:
        if needle in path.read_text(encoding="utf-8").lower():
            hits.append(str(path.relative_to(ROOT)))
    return hits


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True).stdout.strip()


def inspect(url, base):
    parts = urlsplit(url)
    if parts.netloc != "github.com" or parts.path.count("/") != 2:
        return {"cloned": False, "reason": "not a GitHub repository URL"}
    owner, repo = parts.path.strip("/").split("/")
    dest = base / f"{owner}_{repo}"
    if not dest.exists():
        result = subprocess.run(["git", "clone", "-q", "--depth", "1", url, str(dest)],
                                capture_output=True, text=True)
        if result.returncode:
            return {"cloned": False, "reason": result.stderr.strip()[:200]}
    files = [p for p in dest.rglob("*") if p.is_file() and ".git" not in p.parts]
    license_file = next((p for p in sorted(dest.iterdir()) if re.match(r"^(licen[cs]e|copying)", p.name, re.I)), None)
    license_line = ""
    if license_file:
        license_line = next((l.strip() for l in license_file.read_text(errors="ignore").splitlines() if l.strip()), "")
    scripts = [str(p.relative_to(dest)) for p in files if p.suffix in SCRIPT_SUFFIXES]
    network = []
    for p in files:
        if p.suffix in SCRIPT_SUFFIXES and "test" not in str(p.relative_to(dest)).lower():
            for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if NETWORK.search(line):
                    network.append(f"{p.relative_to(dest)}:{n}")
    packaging = [name for name, marker in PACKAGING.items() if (dest / marker).exists()]
    skills = sum(1 for p in files if p.name == "SKILL.md")
    if skills:
        packaging.append(f"Agent Skills ({skills} SKILL.md)")
    return {
        "cloned": True,
        "commit": git("log", "-1", "--format=%h", cwd=dest),
        "last_commit": git("log", "-1", "--format=%cs", cwd=dest),
        "license_file": license_file.name if license_file else None,
        "license_first_line": license_line[:80],
        "files": len(files),
        "scripts": len(scripts),
        "network_lines": network[:20],
        "packaging": packaging,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("urls", nargs="*")
    parser.add_argument("--file", help="text file with one link per line")
    parser.add_argument("--clone", help="directory outside this repository for shallow clones")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    urls = list(args.urls)
    if args.file:
        urls += [l for l in Path(args.file).read_text().splitlines() if l.strip() and not l.startswith("#")]
    if not urls:
        parser.error("give at least one link")
    base = None
    if args.clone:
        base = Path(args.clone).resolve()
        if base == ROOT or ROOT in base.parents:
            parser.error("--clone must be outside this repository")
        base.mkdir(parents=True, exist_ok=True)
    seen, rows = set(), []
    for raw in urls:
        url = clean(raw)
        row = {"received": raw.strip(), "clean": url, "duplicate_in_input": url in seen,
               "known_in": known_locations(url)}
        seen.add(url)
        if base and not row["duplicate_in_input"]:
            row.update(inspect(url, base))
        rows.append(row)
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0
    print("| Link | Already recorded in | License | Last commit | Files / scripts | Network lines | Packaging |")
    print("|------|---------------------|---------|-------------|-----------------|---------------|-----------|")
    for r in rows:
        known = ", ".join(r["known_in"]) or "—"
        if r["duplicate_in_input"]:
            known += " (repeated in the input)"
        if r.get("cloned"):
            lic = r["license_file"] and f"{r['license_file']}: {r['license_first_line']}" or "none"
            print(f"| {r['clean']} | {known} | {lic} | {r['last_commit']} (`{r['commit']}`) | "
                  f"{r['files']} / {r['scripts']} | {len(r['network_lines'])} | {', '.join(r['packaging']) or '—'} |")
        else:
            print(f"| {r['clean']} | {known} | — | — | — | — | {r.get('reason', 'not cloned')} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
