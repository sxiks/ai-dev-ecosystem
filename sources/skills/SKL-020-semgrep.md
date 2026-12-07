---
id: SKL-020
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-009, ADR-010]
---

# Semgrep Scan (Trail of Bits)

## Summary
Runs a Semgrep security scan: detects languages, selects rulesets, asks for approval, runs the scans and merges results to SARIF.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/trailofbits/skills — `plugins/static-analysis/skills/semgrep/SKILL.md` (reviewed at `149d7b2`) |
| Documentation | https://github.com/trailofbits/skills#readme |
| Related ADRs | ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled shell and Python scripts; needs Semgrep installed |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled shell and Python scripts; needs Semgrep installed |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled shell and Python scripts; needs Semgrep installed |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled shell and Python scripts; needs Semgrep installed |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled shell and Python scripts; needs Semgrep installed |

<details>
<summary>Details</summary>

## Key Features
- Presents the scan plan for explicit approval before running
- `scripts/run-scans.sh` generates every command with `--metrics=off`
- Official and third-party rulesets; SARIF output

## Limitations
- Network: downloads rulesets from the Semgrep registry and clones third-party rule repositories
- Requires Semgrep installed
- License CC BY-SA 4.0, including its scripts (ADR-010)
- Ships Codex metadata (`agents/openai.yaml`) that other platforms ignore

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (trailofbits/skills: 7.8).

## Notes
License: CC BY-SA 4.0.

</details>
