---
id: SKL-036
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-002, ADR-009, ADR-010]
---

# Dart and Flutter Patterns (ECC)

## Summary
Dart and Flutter patterns: null safety, immutable state, async composition, widgets, state management, navigation and testing.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Mobile |
| Priority | Low |
| Repository | https://github.com/affaan-m/ECC — `skills/dart-flutter-patterns/SKILL.md` (reviewed at `4adeee67`) |
| Documentation | https://github.com/affaan-m/ECC#readme |
| Related ADRs | ADR-002, ADR-009, ADR-010 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-001) | Plain instructions; no scripts |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-002) | Plain instructions; no scripts |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-003) | Plain instructions; no scripts |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-004) | Plain instructions; no scripts |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills (PLT-005) | Plain instructions; no scripts |

<details>
<summary>Details</summary>

## Key Features
- Null safety and immutable state (sealed classes, Freezed)
- Async composition and streams
- State management (BLoC, Riverpod, Provider), GoRouter, Dio, testing

## Limitations
- Specific to Flutter

## Evaluation
Not scored individually: skills were selected by comparison, and the KES was calculated per source in the RPT-003 architecture review (ECC: 8/10, historical value from RPT-001).

## Notes
License: MIT.

</details>
