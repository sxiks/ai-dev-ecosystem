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

## Repository
https://github.com/trailofbits/skills — `plugins/static-analysis/skills/semgrep/SKILL.md` (reviewed at `149d7b2`)

## Official Documentation
https://github.com/trailofbits/skills#readme

## Category
Skills · Domain: Cybersecurity

## Priority
Medium

## Purpose
Runs a Semgrep security scan: detects languages, selects rulesets, asks for approval, runs the scans and merges results to SARIF.

## Key Features
- Presents the scan plan for explicit approval before running
- `scripts/run-scans.sh` generates every command with `--metrics=off`
- Official and third-party rulesets; SARIF output

## Platform Compatibility

Values follow ADR-005: Native · Fully Compatible · Adaptable · Partially Compatible · Platform-Specific · Unsupported · Not Verified. Every value other than Not Verified needs evidence; evidence taken only from a platform's own documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Bundled shell and Python scripts; needs Semgrep installed |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Bundled shell and Python scripts; needs Semgrep installed |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Bundled shell and Python scripts; needs Semgrep installed |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Bundled shell and Python scripts; needs Semgrep installed |
| Cursor | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Bundled shell and Python scripts; needs Semgrep installed |

## Adapter Requirements
None: the skill directory is copied as is to the platform's skills location (PLT-001 to PLT-005).

## Advantages
- Selected by comparison with the alternatives for its domain (RPT-003 architecture review)
- Uses the Agent Skills format (`SKILL.md`), shared by the five target platforms

## Limitations
- Network: downloads rulesets from the Semgrep registry and clones third-party rule repositories
- Requires Semgrep installed
- License CC BY-SA 4.0, including its scripts (ADR-010)
- Ships Codex metadata (`agents/openai.yaml`) that other platforms ignore

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (trailofbits/skills: 7.8).

## Related ADRs
ADR-009, ADR-010

## Related Resources
Superpowers (ECO-002) provides the workflow skills; this skill adds domain knowledge (ADR-010).

## Last Review
2026-12-02

## Notes
License: CC BY-SA 4.0; keep the source's license and notices (ADR-010). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125).
