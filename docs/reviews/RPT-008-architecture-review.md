# Architecture Review Report

Report ID: RPT-008

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-04

Reviewer: Repository Maintainer

Related Research Report:

- RPT-008-alternative-platforms.md

Related ADRs:

- ADR-005 — Multi-Platform Component Model
- ADR-006 — Models Layer

---

# Objective

Decide how the alternative coding agents, agentic development environments and general agents are recorded (T-124), Phase 7, Iteration 2.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| A sixth target platform | No; ADR-005 keeps five target platforms (2026-12-04) |
| Selection | Approved on 2026-12-04, with both Emdash Classic and Orca adopted |

Alternative agents are recorded as platform files (`PLT-006` onward) that are not targets: their compatibility rows say "Platform-Specific", because they run their own components, and adopted resources get no compatibility column for them.

---

# Selected Resources

| Resource | Decision | Conditions and reasons |
|----------|----------|------------------------|
| PLT-006 Qwen Code | Selective | Free alternative with local models (ADR-006) or free tiers, mainly for a light laptop; set authentication on its daemon before use |
| PLT-007 goose, PLT-008 Mistral Vibe, PLT-009 Pi, PLT-010 OpenHands (with Agent Canvas), PLT-012 Cline | Reference | Mistral Vibe with telemetry off |
| PLT-011 Kilo Code | Reference | Its CLI is a fork of OpenCode |
| PLT-013 DeepSeek Harness | Reference | Developer preview |
| PLT-014 Kimi CLI, PLT-015 Aider, PLT-016 Roo Code | Reference | Reduced activity |
| UTL-022 Emdash Classic | Adopted | Telemetry off (`TELEMETRY_ENABLED=false`); base of the setup guides (T-123) |
| UTL-023 Orca | Adopted | Usage data off; bots off unless needed |
| UTL-024 Claude Squad | Selective | Light terminal option for a light laptop |
| UTL-025 Mux, UTL-026 opcode, UTL-027 Open Design | Reference | opcode is for Claude Code only; Open Design runs from source on Linux |
| REF-006 OpenClaw | Reference | Daily update check on by default, with approximate location |
| REF-007 Hermes Agent | Reference | Input for the automation flows (T-122) |

---

# Review Status

Iteration 2 accepted on 2026-12-04. Phase 7 continues with Iteration 3 (consolidation, RPT-999).
