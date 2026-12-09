#!/usr/bin/env python3
"""Setup installer of ai-dev-ecosystem (T-125, ADR-007, ADR-024).

`check` (read-only) reads the component
manifest (scripts/setup/manifest.toml) and reports, for one reference
machine profile (docs/setup/requirements.md), whether each tested component
is present and configured as recorded:

    OK        present and configured as the manifest expects
    MISSING   not installed, or its file or entry does not exist
    DIFFERS   present, but an expected value or entry is not there
    UNKNOWN   the check could not run (timeout, unreadable file)
    SKIPPED   not for this machine profile

`check` installs, writes and sends nothing. Configuration files are only
read; values of fields whose name contains key, token, secret, password or
env are never printed, and the output of commands marked `hide_output` is
never printed (ADR-024, sections 4 and 5).

`install <step>` runs one install step (ADR-024, section 6). Without
`--apply` it only shows what it would write. With `--apply` it asks for
confirmation, backs up every file it would replace under
~/.cache/ai-dev-ecosystem/backups/, writes, and never deletes anything.
Steps today:
    agents   renders the global agents of the manifest with
             scripts/render_agents.py into a temporary folder and copies
             them into each platform's user agent folder

Usage:
    python3 scripts/ai_dev_setup.py check --machine gpu-workstation
    python3 scripts/ai_dev_setup.py check --machine light-laptop --manifest FILE
    python3 scripts/ai_dev_setup.py install agents --machine light-laptop
    python3 scripts/ai_dev_setup.py install agents --machine light-laptop --apply

Exit code: 0 when every applicable item is OK, 1 otherwise, 2 on an error of
the script or the manifest.
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # noqa: UP036 - clear message on older Python
    sys.exit("ai_dev_setup.py needs Python 3.11 or later (tomllib); see docs/setup/requirements.md")

import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "scripts" / "setup" / "manifest.toml"

KINDS = {"platform", "cli-tool", "plugin", "mcp-server", "config", "agents", "local-model"}
CHECK_TYPES = {"which", "command", "json", "files", "glob"}
ASSERTIONS = {"exists", "equals", "not_equals", "contains", "key_prefix", "rule"}
INSTALL_STEPS = {"agents"}
RENDER_FOLDERS = {"claude", "opencode"}
BACKUPS = Path.home() / ".cache" / "ai-dev-ecosystem" / "backups"
SENSITIVE = re.compile(r"key|token|secret|password|env", re.IGNORECASE)
TIMEOUT = 30
MISSING_VALUE = object()


class ManifestError(Exception):
    pass


# --- manifest -----------------------------------------------------------------


def resource_exists(rid: str) -> bool:
    return any((ROOT / "sources").glob(f"*/{rid}-*.md"))


def ids_of(component: dict) -> list[str]:
    rid = component.get("id")
    return [rid] if isinstance(rid, str) else list(rid or [])


def validate_check(check: dict, where: str) -> None:
    ctype = check.get("type")
    if ctype not in CHECK_TYPES:
        raise ManifestError(f"{where}: check type '{ctype}' not in {sorted(CHECK_TYPES)}")
    needed = {"which": ["name"], "command": ["argv"], "json": ["file", "expect"],
              "files": ["dir", "names"], "glob": ["pattern"]}[ctype]
    for field in needed:
        if field not in check:
            raise ManifestError(f"{where}: check type '{ctype}' needs '{field}'")
    for item in check.get("expect", []):
        if "path" not in item or not (set(item) & ASSERTIONS):
            raise ManifestError(f"{where}: every expect entry needs 'path' and one of {sorted(ASSERTIONS)}")


def load_manifest(path: Path) -> dict:
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ManifestError(f"{path}: {exc}") from exc
    if data.get("schema") != 1:
        raise ManifestError(f"{path}: schema must be 1")
    machines = set(data.get("machines", []))
    platforms = set(data.get("platforms", []))
    if not machines or not platforms:
        raise ManifestError(f"{path}: 'machines' and 'platforms' must be listed")
    for i, pre in enumerate(data.get("prerequisite", []), 1):
        where = f"prerequisite {i} ({pre.get('name', '?')})"
        if not (ROOT / pre.get("source", "")).is_file():
            raise ManifestError(f"{where}: source '{pre.get('source')}' not found")
        validate_check(pre.get("check", {}), where)
    for i, comp in enumerate(data.get("component", []), 1):
        where = f"component {i} ({comp.get('name', '?')})"
        ids = ids_of(comp)
        if not ids:
            raise ManifestError(f"{where}: no id")
        for rid in ids:
            if not resource_exists(rid):
                raise ManifestError(f"{where}: no resource file for {rid} in sources/")
        if comp.get("kind") not in KINDS:
            raise ManifestError(f"{where}: kind '{comp.get('kind')}' not in {sorted(KINDS)}")
        if not set(comp.get("platforms", [])) <= platforms:
            raise ManifestError(f"{where}: unknown platform in {comp.get('platforms')}")
        if not comp.get("machine") or not set(comp["machine"]) <= machines:
            raise ManifestError(f"{where}: machine must be a non-empty subset of {sorted(machines)}")
        tested = str(comp.get("tested", "")).split("#")[0]
        if not tested or not (ROOT / tested).is_file():
            raise ManifestError(f"{where}: 'tested' must name the file that records the manual run (ADR-024)")
        validate_check(comp.get("check", {}), where)
        if "install" in comp:
            inst = comp["install"]
            if inst.get("step") not in INSTALL_STEPS:
                raise ManifestError(f"{where}: install step '{inst.get('step')}' not in {sorted(INSTALL_STEPS)}")
            if inst["step"] == "agents" and (inst.get("render") not in RENDER_FOLDERS
                                             or comp["check"]["type"] != "files"):
                raise ManifestError(f"{where}: the agents step needs render in {sorted(RENDER_FOLDERS)} and a files check")
    return data


# --- checks -------------------------------------------------------------------


def expand(path: str) -> Path:
    return Path(os.path.expanduser(path))


def show(path: str, value) -> str:
    if any(SENSITIVE.search(part) for part in path.split(".")):
        return "(hidden)"
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    return text if len(text) <= 60 else text[:57] + "..."


def lookup(data, path: str):
    node = data
    for part in path.split("."):
        if isinstance(node, dict) and part in node:
            node = node[part]
        else:
            return MISSING_VALUE
    return node


def rule_matches(rule: dict, want: dict) -> bool:
    for field, value in want.items():
        actual = rule.get(field, MISSING_VALUE)
        if actual == value:
            continue
        if isinstance(actual, list) and value in actual:
            continue
        return False
    return True


def contains(value, want: str) -> bool:
    if isinstance(value, str):
        return want in value
    if isinstance(value, list):
        return any(item == want or (isinstance(item, str) and want in item) for item in value) or \
            want in json.dumps(value, ensure_ascii=False)
    if isinstance(value, dict):
        return want in value or want in json.dumps(value, ensure_ascii=False)
    return False


def assert_one(data, item: dict) -> str | None:
    """Return None when the expectation holds, else a short reason."""
    path = item["path"]
    value = lookup(data, path)
    if "not_equals" in item:
        return None if value is MISSING_VALUE or value != item["not_equals"] else \
            f"{path} is {show(path, value)}"
    if value is MISSING_VALUE:
        return f"{path} not set"
    if item.get("exists"):
        return None
    if "equals" in item and value != item["equals"]:
        return f"{path} is {show(path, value)}, expected {show(path, item['equals'])}"
    if "contains" in item and not contains(value, item["contains"]):
        return f"{path} has no {show(path, item['contains'])}"
    if "key_prefix" in item:
        ok = isinstance(value, dict) and any(k.startswith(item["key_prefix"]) and v for k, v in value.items())
        if not ok:
            return f"{path} has no enabled {item['key_prefix']}*"
    if "rule" in item:
        rules = value if isinstance(value, list) else []
        if not any(isinstance(r, dict) and rule_matches(r, item["rule"]) for r in rules):
            return f"{path} has no rule {show(path, item['rule'])}"
    return None


def run_check(check: dict) -> tuple[str, str]:
    ctype = check["type"]
    if ctype == "which":
        found = shutil.which(check["name"])
        return ("OK", "") if found else ("MISSING", f"{check['name']} not on PATH")

    if ctype == "command":
        argv = check["argv"]
        if not shutil.which(argv[0]):
            return "MISSING", f"{argv[0]} not on PATH"
        try:
            proc = subprocess.run(argv, capture_output=True, text=True, timeout=TIMEOUT,
                                  stdin=subprocess.DEVNULL, check=False)
        except subprocess.TimeoutExpired:
            return "UNKNOWN", f"no answer in {TIMEOUT} s"
        except OSError as exc:
            return "UNKNOWN", type(exc).__name__
        output = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode != 0:
            status = "MISSING" if check.get("missing_if_fail") else "DIFFERS"
            return status, check.get("fail_detail", f"exit code {proc.returncode}")
        pattern = check.get("match")
        if pattern and not re.search(pattern, output, re.MULTILINE):
            if check.get("hide_output"):
                return "DIFFERS", "unexpected output (hidden)"
            first = output.strip().splitlines()[0] if output.strip() else "(no output)"
            return "DIFFERS", f"got: {first[:60]}"
        return "OK", ""

    if ctype == "json":
        path = expand(check["file"])
        if not path.is_file():
            return "MISSING", f"{check['file']} not found"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            return "UNKNOWN", f"{check['file']} not readable as JSON ({type(exc).__name__})"
        reasons = [r for r in (assert_one(data, item) for item in check["expect"]) if r]
        if not reasons:
            return "OK", ""
        if all(r.endswith(" not set") for r in reasons) and len(reasons) == len(check["expect"]):
            return "MISSING", "; ".join(reasons)
        return "DIFFERS", "; ".join(reasons)

    if ctype == "files":
        folder = expand(check["dir"])
        suffix = check.get("suffix", ".md")
        missing = [n for n in check["names"] if not (folder / f"{n}{suffix}").is_file()]
        if not missing:
            return "OK", f"{len(check['names'])} files"
        if len(missing) == len(check["names"]):
            return "MISSING", f"none of the {len(missing)} files in {check['dir']}"
        return "DIFFERS", f"{len(missing)} missing: {', '.join(missing[:5])}" + (" ..." if len(missing) > 5 else "")

    if ctype == "glob":
        found = glob.glob(os.path.expanduser(check["pattern"]))
        return ("OK", "") if found else ("MISSING", f"nothing matches {check['pattern']}")

    return "UNKNOWN", f"check type {ctype}"


# --- report -------------------------------------------------------------------


def label(component: dict) -> str:
    ids = ids_of(component)
    return ids[0] if len(ids) == 1 else f"{ids[0]} +{len(ids) - 1}"


def cmd_check(args: argparse.Namespace) -> int:
    try:
        manifest = load_manifest(Path(args.manifest))
    except ManifestError as exc:
        print(f"[ERROR] manifest: {exc}", file=sys.stderr)
        return 2
    if args.machine not in manifest["machines"]:
        print(f"[ERROR] --machine must be one of {manifest['machines']}", file=sys.stderr)
        return 2

    counts: dict[str, int] = {}
    print(f"ai-dev-ecosystem setup check (read-only), machine profile: {args.machine}")
    print(f"Manifest: {Path(args.manifest).resolve().relative_to(ROOT) if Path(args.manifest).resolve().is_relative_to(ROOT) else args.manifest}\n")

    print("Prerequisites")
    for pre in manifest.get("prerequisite", []):
        status, detail = run_check(pre["check"])
        counts[status] = counts.get(status, 0) + 1
        print(f"  {status:<8} {pre['name']:<44} {detail}".rstrip())

    print("\nComponents")
    for comp in manifest.get("component", []):
        where = ", ".join(comp.get("platforms", [])) or "-"
        if args.machine not in comp["machine"]:
            status, detail = "SKIPPED", f"not for {args.machine}"
        else:
            status, detail = run_check(comp["check"])
        counts[status] = counts.get(status, 0) + 1
        print(f"  {status:<8} {label(comp):<11} {comp['name']:<32} {where:<12} {detail}".rstrip())

    order = ["OK", "MISSING", "DIFFERS", "UNKNOWN", "SKIPPED"]
    print("\nSummary: " + ", ".join(f"{counts[s]} {s}" for s in order if counts.get(s)))
    print("Nothing was changed.")
    problems = sum(counts.get(s, 0) for s in ("MISSING", "DIFFERS", "UNKNOWN"))
    return 0 if problems == 0 else 1


# --- install ------------------------------------------------------------------


def render_agents(ids: list[str], out: Path) -> str | None:
    """Render the agents into `out`; return an error message or None."""
    proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "render_agents.py"), "--only", ",".join(ids),
                           "--out", str(out)], capture_output=True, text=True, check=False, stdin=subprocess.DEVNULL)
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-3:]
        return "render_agents.py failed: " + " | ".join(tail)
    return None


def plan_agents(comp: dict, rendered: Path) -> tuple[list[tuple[str, Path, Path]], str | None]:
    """Compare the rendered files with the installed ones: (state, source, target) per file."""
    source_dir = rendered / comp["install"]["render"]
    target_dir = expand(comp["check"]["dir"])
    names = comp["check"]["names"]
    produced = {p.stem for p in source_dir.glob("*.md")}
    if produced != set(names):
        extra, missing = sorted(produced - set(names)), sorted(set(names) - produced)
        return [], f"manifest and rendering disagree (not rendered: {missing}, not listed: {extra})"
    plan = []
    for name in names:
        src, dst = source_dir / f"{name}.md", target_dir / f"{name}.md"
        if not dst.exists():
            state = "NEW"
        elif dst.read_bytes() == src.read_bytes():
            state = "SAME"
        else:
            state = "CHANGED"
        plan.append((state, src, dst))
    return plan, None


def cmd_install(args: argparse.Namespace) -> int:
    try:
        manifest = load_manifest(Path(args.manifest))
    except ManifestError as exc:
        print(f"[ERROR] manifest: {exc}", file=sys.stderr)
        return 2
    if args.machine not in manifest["machines"]:
        print(f"[ERROR] --machine must be one of {manifest['machines']}", file=sys.stderr)
        return 2
    comps = [c for c in manifest.get("component", [])
             if c.get("install", {}).get("step") == args.step and args.machine in c["machine"]]
    if not comps:
        print(f"Nothing in the manifest for step '{args.step}' on {args.machine}.")
        return 0

    ids = sorted({rid for c in comps for rid in ids_of(c)})
    mode = "apply" if args.apply else "preview, nothing is written"
    print(f"ai-dev-ecosystem install step: {args.step} ({mode}), machine profile: {args.machine}\n")
    with tempfile.TemporaryDirectory(prefix="ai-dev-render-") as tmp:
        error = render_agents(ids, Path(tmp))
        if error:
            print(f"[ERROR] {error}", file=sys.stderr)
            return 2
        plans = []
        for comp in comps:
            plan, error = plan_agents(comp, Path(tmp))
            if error:
                print(f"[ERROR] {comp['name']} ({', '.join(comp['platforms'])}): {error}", file=sys.stderr)
                return 2
            plans.append((comp, plan))

        writes = 0
        for comp, plan in plans:
            target_dir = comp["check"]["dir"]
            others = len({p.name for p in expand(target_dir).glob("*.md")} - {d.name for _, _, d in plan}) \
                if expand(target_dir).is_dir() else 0
            print(f"{', '.join(comp['platforms'])}: {target_dir}")
            for state in ("NEW", "CHANGED", "SAME"):
                names = [d.stem for s, _, d in plan if s == state]
                if names:
                    shown = str(len(names)) if state == "SAME" else ", ".join(names)
                    print(f"  {state:<8} {shown}")
            if others:
                print(f"  {'OTHER':<8} {others} other agent files, left untouched")
            writes += sum(1 for s, _, _ in plan if s != "SAME")

        if writes == 0:
            print("\nNothing to write: every agent file is already up to date.")
            return 0
        if not args.apply:
            print(f"\nWould write {writes} files. Run again with --apply to write them.")
            return 0
        if not sys.stdin.isatty():
            print("[ERROR] --apply needs a terminal to confirm.", file=sys.stderr)
            return 2
        answer = input(f"\nWrite {writes} files? Files marked CHANGED are backed up first. Type yes to continue: ")
        if answer.strip() != "yes":
            print("Cancelled. Nothing was written.")
            return 1

        backup_root = BACKUPS / time.strftime("%Y%m%d-%H%M%S")
        wrote_opencode = False
        for comp, plan in plans:
            for state, src, dst in plan:
                if state == "SAME":
                    continue
                if state == "CHANGED":
                    keep = backup_root / comp["install"]["render"] / dst.name
                    keep.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(dst, keep)
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
                print(f"  wrote {dst}")
                wrote_opencode = wrote_opencode or "opencode" in comp["platforms"]
        if backup_root.exists():
            print(f"Backups of the replaced files: {backup_root}")
        if wrote_opencode:
            print('OpenCode keeps its configuration until its background service restarts: pkill -f "opencode serve --service"')
        print("Done. Check with: python3 scripts/ai_dev_setup.py check --machine " + args.machine)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="report what is installed and configured; changes nothing")
    check.add_argument("--machine", required=True, help="reference machine profile (docs/setup/requirements.md)")
    check.add_argument("--manifest", default=str(MANIFEST), help="component manifest (default: scripts/setup/manifest.toml)")
    install = sub.add_parser("install", help="run one install step; previews unless --apply is given")
    install.add_argument("step", choices=sorted(INSTALL_STEPS))
    install.add_argument("--machine", required=True, help="reference machine profile (docs/setup/requirements.md)")
    install.add_argument("--apply", action="store_true", help="write the files, after a confirmation")
    install.add_argument("--manifest", default=str(MANIFEST), help="component manifest (default: scripts/setup/manifest.toml)")
    args = parser.parse_args()
    return cmd_check(args) if args.command == "check" else cmd_install(args)


if __name__ == "__main__":
    sys.exit(main())
