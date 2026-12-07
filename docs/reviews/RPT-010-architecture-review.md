# Architecture Review Report

Report ID: RPT-010

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-06

Reviewer: Repository Maintainer

Related Research Report:

- RPT-010-new-sources.md

Related ADRs:

- ADR-010 — Skill Layer Composition
- ADR-011 — Plugin, MCP Server and Mod Layer
- ADR-015 — Language Servers and Command-Line Checks per Domain

---

# Objective

Decide the sources supplied by the maintainer on 2026-12-06 before the consolidation (Phase 7, Iteration 4).

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Scope | New sources, their alternatives and the security and dependency tools; Phase 7 gains Iterations 4 to 7 (2026-12-06) |
| unslop-anything, unslop, Understand Anything | Adopted (unslop-anything: local scanner only; unslop: CC BY 4.0 attribution kept; Understand Anything: base profile, on demand, `.ua/` out of Git) |
| License evidence | An explicit declaration in the README or a manifest is valid without a LICENSE file; no declaration, no license assumed (ADR-010); SKL-001 stays adopted |
| Security tools | Strix rejected; ZAP adopted; Nuclei selective; Darkmoon reference (ADR-015) |
| Dependency checks | OSV-Scanner adopted, pip-audit selective, `npm audit` as a check (ADR-015) |
| Selection | Approved on 2026-12-06 with the changes above |

---

# Selected Resources

| Resource | Decision | Conditions and reasons |
|----------|----------|------------------------|
| MCP-028 Engram | Adopted | Local mode, cloud off; already installed (workstation) |
| SKL-064 unslop-anything, SKL-069 unslop, SKL-068 Understand Anything | Adopted | Conditions above |
| SKL-065 break-ui, SKL-066 mobile-native | Adopted | Frontend and Mobile |
| SKL-067 animate-expo, UTL-030 skills CLI, MDL-008 Nemotron 3 Ultra | Selective | React Native projects; telemetry off; privacy rule of ADR-006 |
| UTL-031 ZAP, UTL-034 OSV-Scanner | Adopted | Own apps only; offline mode for private repositories |
| UTL-032 Nuclei, UTL-035 pip-audit | Selective | Complementary scans; Python projects needing fixes or an SBOM |
| UTL-033 Darkmoon, PLG-025, PLG-026, MCP-029, SKL-070, SKL-071, REF-008, REF-009 | Reference | Overlap, license or scope |
| Strix | Rejected | No resource file; recorded in `research/research-sources.md` |

---

# Review Status

Accepted on 2026-12-06. Resource files written with `scripts/new_resource.py`.
