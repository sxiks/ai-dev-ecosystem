# Compatibility Testing Protocol (T-104)

**Status:** proposed in RPT-013 (2026-12-06) for Phase 8. Round 1 was run on 2026-12-08 on the GPU workstation profile (results in the resource files of the `base` profile and in PLT-001 and PLT-002), and round 2 the same day in a short form on the light laptop profile (`AGENTS.md`, shell permission prompt, Superpowers skill triggering, MOD-001 block; Engram Git Sync had been checked between both profiles in round 1). Rounds 3 to 6 are run on demand, when a real project needs a profile or platform (maintainer decision of 2026-12-08). Results recorded before round 1 (setup tests of 2026-12-07 and 2026-12-08) use the shorter form `Tested <date> (<platform> <version>)`. This protocol says how a compatibility value moves from *documented* to *tested*; it installs nothing by itself.

---

## 1. Rules

1. A value changes only with evidence from a run on a test machine, recorded in the resource file.
2. Test on a scratch project, never on a educational, partner, client or private repository.
3. One platform and one component at a time; record the platform version and the component commit or version.
4. Network-using steps (installers, template updates) are run only by the maintainer.
5. A failed test is a result, not a problem: it is recorded and the value is lowered.

## 2. Order

| Round | What | Why |
|-------|------|-----|
| 1 | `base` profile (Superpowers, Engram, Understand Anything, Gitleaks, OSV-Scanner) on OpenCode 2 and Claude Code, on the first test machine | Used in every session |
| 2 | The same on a second machine with fewer resources (light laptop profile) | Checks the light profile |
| 3 | One domain profile at a time, when a project starts using it (backend, frontend, data) | Real use first; on demand |
| 4 | Codex CLI and Grok Build, when they are installed | Next targets; on demand |
| 5 | Gemini CLI with an API key, when it is installed | Access mode uncertain (RPT-013 §4); on demand |
| 6 | Selective components, when a project needs them | On demand |

## 3. Smoke Test per Layer

| Layer | Pass when |
|-------|-----------|
| Platform | Starts, reads `AGENTS.md` (or its own file), runs one shell command with approval |
| Skill | Listed by the platform, loads when its trigger phrase is used, its steps run |
| Agent or subagent | Listed, runs a small task, returns to the main session; a read-only subagent cannot edit a file; on Codex CLI it runs when named in the prompt (ADR-019) |
| Model tier (ADR-020) | The subagent runs on the model of its tier, checked in the platform's usage view or ccusage; on Grok Build the `model` field is honored |
| MCP server | Connects, lists its tools, one read-only call succeeds |
| Plugin or mod | Installs, its command or view appears, can be turned off |
| Language server | Diagnostics appear for a file with a known error |
| Command-line check | Runs on the scratch project and reports a planted issue |
| Model | Answers through the platform; one tool call succeeds |
| Memory (Engram) | A saved note is found from a new session and from the other machine after Git Sync |
| Usage report (ccusage) | Reports the test session for that platform, with `--offline` |

## 4. Evidence Format

In the resource file, Platform Compatibility table, Evidence column:

`Tested on <machine profile>, <YYYY-MM-DD>: <platform> <version>, <component> <commit or version> — <what passed or failed>`

The Compatibility value follows ADR-005: *Native* or *Fully Compatible* when everything passed; *Partially Compatible* with the lost functions listed; *Unsupported* when the smoke test fails.

## 5. Recording

- After each round: update the resource files, regenerate the catalog (`scripts/update_indexes.sh`) and the status counts.
- A round closes when every component in it has a dated result.
- Steps that worked are copied to the setup hub (T-123) and later automated (T-125, ADR-007).
