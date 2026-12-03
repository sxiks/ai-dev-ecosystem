#!/usr/bin/env python3
"""Check the relative links of the repository's Markdown files.

Every relative link must point to an existing file or directory, and a link
with an anchor (`file.md#section`) must match a heading of the target file.
External links (http, https, mailto) are not checked: they would need the
network. Code blocks and inline code are ignored.

Usage:
    python3 scripts/check_links.py              # every tracked Markdown file
    python3 scripts/check_links.py FILE [...]   # only these files

Exit status: 0 when every link resolves, 1 otherwise.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")


def markdown_files(args):
    if args:
        return [Path(a).resolve() for a in args]
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / line for line in out.splitlines() if line]


def slug(heading):
    """GitHub heading anchor: lower case, punctuation removed, spaces to hyphens."""
    text = re.sub(r"<[^>]+>", "", heading).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path):
    found, counts, in_fence = set(), {}, False
    for line in path.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("#"):
            base = slug(line.lstrip("#"))
            n = counts.get(base, 0)
            counts[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def links(path):
    in_fence = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK.findall(INLINE_CODE.sub("", line)):
            yield number, target


def main(args):
    problems = 0
    cache = {}
    for path in markdown_files(args):
        for number, target in links(path):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            rel = path.relative_to(ROOT)
            if not dest.exists():
                print(f"[FAIL] {rel}:{number}: {target} (not found)")
                problems += 1
                continue
            if anchor and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors(dest)
                if anchor not in cache[dest]:
                    print(f"[FAIL] {rel}:{number}: {target} (no heading #{anchor})")
                    problems += 1
    if problems:
        print(f"[FAIL] {problems} broken link(s)")
        return 1
    print("[ OK ] Every relative link resolves.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
