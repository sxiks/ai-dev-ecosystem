---
id: SKL-064
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-010-new-sources.md, https://github.com/erkamyaman/unslop-anything]
---

# unslop-anything

## Summary
Finds and fixes AI-looking UI and UX in mobile apps, web apps and websites, with an offline scanner.

## At a Glance

| | |
|---|---|
| Category | Skills · Design review · Domain: UI/UX design, Mobile |
| Priority | Medium |
| Repository | https://github.com/erkamyaman/unslop-anything (reviewed at `88363dd`) |
| Documentation | https://github.com/erkamyaman/unslop-anything |
| Related ADRs | ADR-010 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |

<details>
<summary>Details</summary>

## Key Features
- Mobile stacks: SwiftUI, UIKit, Compose, React Native, Expo, Flutter
- `detect.js` scan without network calls

## Limitations
- Scripts under `research/` fetch web pages: do not run them

## Notes
License: MIT. Adopted on 2026-12-06 for web and mobile projects: use the local `detect.js` scan; never run the `research/` scripts automatically (they call the network). On web projects SKL-047 stays the finish gate.
</details>
