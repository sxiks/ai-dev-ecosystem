#!/usr/bin/env python3
"""Build the resource catalog from the resource files in sources/.

Usage:
  build_catalog.py --markdown       write sources/CATALOG.md (tracked)
  build_catalog.py --html           write build/catalog.html (local, not tracked)
  build_catalog.py --json FILE      write the catalog data as JSON

The resource files are the only input: front matter (ADR-004), the
Summary and Category sections, and the Platform Compatibility table
(ADR-005). Nothing is published; the HTML file is opened locally.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"

PLATFORMS = ["OpenCode", "Claude Code", "Codex CLI", "Gemini CLI", "Grok Build"]
DOMAINS = ["Backend", "UI/UX design", "Frontend", "Cybersecurity", "AI engineering",
           "Machine learning", "Data analysis", "Data engineering",
           "DevOps and infrastructure", "Mobile", "Cross-cutting"]
LAYERS = [("agents", "Agents"), ("subagents", "Subagents"), ("skills", "Skills"), ("mods", "Mods"), ("plugins", "Plugins"), ("mcps", "MCP servers"),
          ("ecosystems", "Ecosystems"), ("platforms", "Platforms"), ("methodologies", "Methodologies"),
          ("utilities", "Utilities"), ("lsps", "Language servers"), ("workflows", "Workflows"),
          ("prompts", "Prompts"), ("references", "References"), ("models", "Models")]
MATRIX = [("Agents and subagents", ["agents", "subagents"]), ("Skills", ["skills"]), ("Mods, plugins and MCP", ["mods", "plugins", "mcps"]),
          ("Utilities, methodologies and language servers", ["utilities", "methodologies", "lsps", "workflows"]),
          ("Models", ["models"])]
DECISIONS = ["adopted", "selective", "reference", "candidate", "rejected", "superseded"]
SYMBOL = {"Native": "◆", "Fully Compatible": "●", "Adaptable": "◐", "Partially Compatible": "◔",
          "Platform-Specific": "■", "Unsupported": "✕", "Not Verified": "·"}
RULES = [
    "Lifecycle fields (`research_status`, `decision`, `kind`): [ADR-004](../docs/decisions/ADR-004-resource-lifecycle.md).",
    "Compatibility scale and evidence: [ADR-005](../docs/decisions/ADR-005-multi-platform-component-model.md). Tested values say so in their evidence (first tests on 2026-12-07: hosted models on OpenCode 2, T-136); platform tests of T-104 are pending. Adopted and selective resources have a documented value on every platform; \"Not Verified\" remains only on other decisions.",
    "Installation belongs to the setup automation of this repository and only covers tested steps: [ADR-007](../docs/decisions/ADR-007-platform-setup-automation.md), [docs/setup](../docs/setup/README.md).",
    "Keep each source's license and notices; skills accept OSI or CC BY/BY-SA licenses: [ADR-008](../docs/decisions/ADR-008-agent-layer-composition.md), [ADR-010](../docs/decisions/ADR-010-skill-layer-composition.md).",
    "Agents run the command-line checks of each domain before review; language servers only on Claude Code and Grok Build: [ADR-015](../docs/decisions/ADR-015-language-servers-and-checks.md).",
    "Superpowers (ECO-002) provides the workflow skills; domain skills add knowledge, and skill directories are copied as is to each platform's skills location (PLT-001 to PLT-005): [ADR-010](../docs/decisions/ADR-010-skill-layer-composition.md).",
    "Mods (ADR-013) and plugins run with the user's permissions: review their source before installing (on Claude Code, `claude plugin validate`): [ADR-011](../docs/decisions/ADR-011-plugin-mcp-mod-layer.md).",
    "MCP credentials come from environment variables and are never stored in this repository: [ADR-011](../docs/decisions/ADR-011-plugin-mcp-mod-layer.md).",
    "OpenCode means OpenCode 2: [ADR-012](../docs/decisions/ADR-012-opencode-2-target.md).",
    "Scan skills and plugins with SkillSpector (UTL-006, static mode `--no-llm`) before installing them.",
]


def section(body, name):
    m = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |^<details>|^</details>|\Z)", body, re.S | re.M)
    return m.group(1).strip() if m else ""


def glance(body, label):
    m = re.search(rf"^\| {re.escape(label)} \| (.*) \|$", body, re.M)
    return m.group(1).strip() if m else ""


def load():
    items = []
    for path in sorted(SOURCES.glob("*/[A-Z]*-[0-9]*.md")):
        text = path.read_text(encoding="utf-8")
        fm_text, body = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S).groups()
        fm = dict(re.findall(r"^(\w+): ([^\n#]+?)\s*(?:#.*)?$", fm_text, re.M))
        title = re.search(r"^# (.+)$", body, re.M).group(1).strip()
        category = glance(body, "Category") or section(body, "Category").splitlines()[0]
        dm = re.search(r"Domain: (.+)$", category)
        domains = []
        if dm:
            for d in re.split(r";\s*", re.sub(r"\s*\(.*?\)", "", dm.group(1))):
                d = d.strip()
                d = next((x for x in DOMAINS if x.lower() == d.lower()), d)
                domains.append(d)
        compat, evidence = {}, {}
        for p in PLATFORMS:
            m = re.search(rf"^\| {re.escape(p)} \| ([^|]+?) \| ([^|]*?) \|", body, re.M)
            compat[p] = m.group(1).strip() if m else "Not Verified"
            evidence[p] = m.group(2).strip() if m else "—"
        items.append({
            "id": fm["id"].strip(), "title": title, "layer": path.parent.name,
            "kind": fm.get("kind", "").strip(), "research_status": fm.get("research_status", "").strip(),
            "decision": fm.get("decision", "").strip(),
            "summary": section(body, "Summary").splitlines()[0] if section(body, "Summary") else "",
            "priority": glance(body, "Priority") or section(body, "Priority"),
            "domains": domains, "compat": compat, "evidence": evidence,
            "path": f"{path.parent.name}/{path.name}",
        })
    return items


def link(it):
    return f"[{it['id']}]({it['path']})"


def markdown(items):
    used = [d for d in DECISIONS if any(i["decision"] == d for i in items)]
    out = ["# Resource Catalog", "",
           "Generated by `scripts/build_catalog.py` from the resource files; do not edit by hand. "
           "`scripts/update_indexes.sh` regenerates it together with the category indexes.", "",
           "Interactive local version: `python3 scripts/build_catalog.py --html` writes `build/catalog.html`, "
           "a file that is opened in the browser and is neither tracked nor published.", "",
           "## Summary", "",
           "| Layer | " + " | ".join(d.capitalize() for d in used) + " | Total |",
           "|-------|" + "------:|" * (len(used) + 1)]
    for key, label in LAYERS:
        c = Counter(i["decision"] for i in items if i["layer"] == key)
        if c:
            out.append(f"| {label} | " + " | ".join(str(c.get(d, 0) or "—") for d in used) + f" | {sum(c.values())} |")
    c = Counter(i["decision"] for i in items)
    out.append("| **All** | " + " | ".join(f"**{c.get(d, 0)}**" for d in used) + f" | **{len(items)}** |")
    out += ["", "```mermaid", "pie showData title Decisions"]
    out += [f'    "{d.capitalize()}" : {c[d]}' for d in DECISIONS if c.get(d)]
    out += ["```", "", "## Coverage by Domain", "",
            "Adopted and selective components per development domain (ADR-009). The coverage status of each layer is recorded in "
            "`docs/status/project-status.json` (`domain_coverage`).", "",
            "| Domain | " + " | ".join(m[0] for m in MATRIX) + " |", "|--------|" + "--------|" * len(MATRIX)]
    chosen = [i for i in items if i["decision"] in ("adopted", "selective")]
    for d in DOMAINS:
        cells = []
        for _, layers in MATRIX:
            sel = [i for i in chosen if i["layer"] in layers and d in i["domains"]]
            cells.append("<br>".join(f"{link(i)} {i['title']}" for i in sel) or "—")
        out.append(f"| {d} | " + " | ".join(cells) + " |")
    out += ["", "## Platform Compatibility", "",
            "Adopted and selective resources. " + " · ".join(f"{s} {v}" for v, s in SYMBOL.items()) + ".", "",
            "Every value comes from documentation and is untested (T-104); the evidence is in each resource file.", ""]
    for key, label in LAYERS:
        sel = [i for i in chosen if i["layer"] == key]
        if not sel:
            continue
        out += [f"### {label}", "", "| ID | Resource | Decision | " + " | ".join(PLATFORMS) + " |",
                "|----|----------|----------|" + ":---:|" * len(PLATFORMS)]
        for i in sel:
            out.append(f"| {link(i)} | {i['title']} | {i['decision']} | " +
                       " | ".join(SYMBOL.get(i["compat"][p], "?") for p in PLATFORMS) + " |")
        out.append("")
    others = [i for i in items if i["decision"] not in ("adopted", "selective")]
    out += ["## Other Resources", "", "<details>", f"<summary>Reference, rejected and candidate resources ({len(others)})</summary>", "",
            "| ID | Resource | Decision | Kind | Summary |", "|----|----------|----------|------|---------|"]
    for i in sorted(others, key=lambda x: (DECISIONS.index(x["decision"]), x["id"])):
        out.append(f"| {link(i)} | {i['title']} | {i['decision']} | {i['kind']} | {i['summary']} |")
    out += ["", "</details>", "", "## Rules for Every Resource", ""]
    out += [f"- {r}" for r in RULES]
    return "\n".join(out) + "\n"


HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ai-dev-ecosystem · Resource Catalog</title>
<style>
:root{--bg:#f7f7f5;--card:#fff;--ink:#1d1d1b;--mute:#6b6b66;--line:#e4e3de;--acc:#2f5d8a;
--native:#1f7a4d;--full:#2e9e64;--adapt:#c98a12;--part:#d06a1f;--spec:#8a8a85;--uns:#b3261e;--nv:#c9c8c2}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--card:#1f1f1d;--ink:#ecebe6;--mute:#a09f99;--line:#33332f;--acc:#7fb0e0;--nv:#55554f}}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--ink)}
header{padding:20px 24px 8px}h1{margin:0;font-size:20px}header p{margin:4px 0 0;color:var(--mute)}
.bar{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 24px;display:flex;flex-wrap:wrap;gap:8px;border-bottom:1px solid var(--line)}
input,select{font:inherit;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--ink)}
input{flex:1 1 220px}.count{align-self:center;color:var(--mute);margin-left:auto}
main{padding:16px 24px 40px;display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:12px;align-items:start}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;cursor:pointer}
.card:hover{border-color:var(--acc)}.top{display:flex;gap:8px;align-items:baseline}.id{font:600 12px ui-monospace,monospace;color:var(--mute);white-space:nowrap}
.title{font-weight:600}.sum{color:var(--mute);margin:0}.chips{display:flex;flex-wrap:wrap;gap:4px}
.chip{font-size:11px;padding:1px 7px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}
.dec{font-weight:600}.dec.adopted{color:var(--native);border-color:var(--native)}.dec.selective{color:var(--adapt);border-color:var(--adapt)}
.dec.rejected{color:var(--uns);border-color:var(--uns)}.plats{display:grid;grid-template-columns:repeat(5,1fr);gap:4px}
.p{font-size:10.5px;text-align:center;padding:3px 0;border-radius:5px;color:#fff;white-space:nowrap}
.v-Native{background:var(--native)}.v-Fully{background:var(--full)}.v-Adaptable{background:var(--adapt)}.v-Partially{background:var(--part)}
.v-Platform-Specific{background:var(--spec)}.v-Unsupported{background:var(--uns)}.v-Not{background:var(--nv);color:var(--ink)}
.ev{display:none;font-size:12px;border-top:1px solid var(--line);padding-top:8px}.card.open .ev{display:block}
.ev table{width:100%;table-layout:fixed;border-collapse:collapse}.ev td{padding:3px 6px 3px 0;vertical-align:top;overflow-wrap:anywhere}.ev td:first-child{width:23%}.ev td:nth-child(2){width:27%;overflow-wrap:normal}
code{font:12px ui-monospace,monospace}.legend{display:flex;flex-wrap:wrap;gap:6px;padding:0 24px 6px;font-size:12px;color:var(--mute)}.legend span{display:inline-flex;align-items:center;gap:4px}.legend i{width:12px;height:12px;border-radius:3px;display:inline-block}.ev a{color:var(--acc)}footer{padding:0 24px 24px;color:var(--mute);font-size:12px}
</style></head><body>
<header><h1>Resource Catalog</h1><p>Generated from the resource files by <code>scripts/build_catalog.py</code>. Compatibility values are documented, not tested (T-104). Click a card for the evidence.</p></header>
<div class="legend"><span><i class="v-Native"></i>Native</span><span><i class="v-Fully"></i>Fully Compatible</span><span><i class="v-Adaptable"></i>Adaptable</span><span><i class="v-Partially"></i>Partially Compatible</span><span><i class="v-Platform-Specific"></i>Platform-Specific</span><span><i class="v-Unsupported"></i>Unsupported</span><span><i class="v-Not"></i>Not Verified</span></div>
<div class="bar"><input id="q" placeholder="Search ID, name or summary">
<select id="layer"></select><select id="domain"></select><select id="decision"></select><select id="plat"></select>
<span class="count" id="count"></span></div>
<main id="grid"></main>
<footer>Local file: not tracked and not published. Regenerate with <code>python3 scripts/build_catalog.py --html</code>.</footer>
<script>
const DATA = __DATA__;
const P = ["OpenCode","Claude Code","Codex CLI","Gemini CLI","Grok Build"];
const OK = ["Native","Fully Compatible","Adaptable","Partially Compatible"];
const $ = id => document.getElementById(id);
function opts(el, label, values){ el.innerHTML = `<option value="">${label}</option>` + values.map(v=>`<option>${v}</option>`).join(""); }
opts($("layer"), "All layers", [...new Set(DATA.map(d=>d.layer))]);
opts($("domain"), "All domains", [...new Set(DATA.flatMap(d=>d.domains))].sort());
opts($("decision"), "All decisions", [...new Set(DATA.map(d=>d.decision))]);
opts($("plat"), "Any platform", P.map(p=>"Works on "+p));
const esc = s => String(s).replace(/[&<>"]/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const md = s => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>");
const SHORT = {"OpenCode":"OpenCode","Claude Code":"Claude","Codex CLI":"Codex","Gemini CLI":"Gemini","Grok Build":"Grok"};
function cls(v){ return "p v-" + v.split(" ")[0]; }
function render(){
  const q = $("q").value.toLowerCase(), l = $("layer").value, d = $("domain").value, k = $("decision").value, p = $("plat").value.replace("Works on ","");
  const rows = DATA.filter(x => (!q || (x.id+" "+x.title+" "+x.summary).toLowerCase().includes(q)) && (!l || x.layer===l)
    && (!d || x.domains.includes(d)) && (!k || x.decision===k) && (!p || OK.includes(x.compat[p])));
  $("count").textContent = rows.length + " of " + DATA.length;
  $("grid").innerHTML = rows.map(x => `<div class="card" onclick="this.classList.toggle('open')">
    <div class="top"><span class="id">${x.id}</span><span class="title">${esc(x.title)}</span></div>
    <p class="sum">${md(x.summary)}</p>
    <div class="chips"><span class="chip dec ${x.decision}">${x.decision}</span><span class="chip">${x.layer}</span>${x.domains.map(m=>`<span class="chip">${esc(m)}</span>`).join("")}</div>
    <div class="plats">${P.map(pl=>`<span class="${cls(x.compat[pl])}" title="${pl}: ${x.compat[pl]}">${SHORT[pl]}</span>`).join("")}</div>
    <div class="ev"><table>${P.map(pl=>`<tr><td><b>${pl}</b></td><td>${esc(x.compat[pl])}</td><td>${md(x.evidence[pl])}</td></tr>`).join("")}</table>
    <p><a href="../sources/${x.path}" onclick="event.stopPropagation()">Open the resource file</a></p></div></div>`).join("");
}
["q","layer","domain","decision","plat"].forEach(id => $(id).addEventListener("input", render));
render();
</script></body></html>
"""


def main(argv):
    items = load()
    if "--markdown" in argv:
        (SOURCES / "CATALOG.md").write_text(markdown(items), encoding="utf-8")
        print("[ OK ] sources/CATALOG.md updated.")
    if "--html" in argv:
        out = ROOT / "build" / "catalog.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(HTML.replace("__DATA__", json.dumps(items, ensure_ascii=False)), encoding="utf-8")
        print(f"[ OK ] {out.relative_to(ROOT)} written (local file, not tracked).")
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    if not any(a in argv for a in ("--markdown", "--html", "--json")):
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
