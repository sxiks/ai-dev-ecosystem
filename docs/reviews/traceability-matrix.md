# Traceability Matrix

Status: Active

---

# Architecture Traceability

| ADR | Ecosystem | Components | Status |
|------|-----------|------------|--------|
| ADR-001 | ECO-002 | Agents, Skills, MCPs, Workflows | Active |
| ADR-002 | ECO-003 | Curated Components | Active |
| ADR-003 | ECO-001 | Reference Knowledge | Active |
| ADR-008 | ECO-002, ECO-003 | Agent layer: Superpowers workflow subagents and seven standalone agents (AGT-010 to AGT-016) | Active |
| ADR-009 | — | Ten development domains; twelve domain agents (AGT-017 to AGT-028) | Active |
| ADR-010 | ECO-002 | Skill layer: Superpowers workflow skills and 29 domain skills (SKL-001, SKL-009 to SKL-036) | Active |
| ADR-011 | — | Plugin, MCP server and mod layer (PLG-001, PLG-003 to PLG-013, PLG-015 to PLG-020; MCP-004 to MCP-007, MCP-012 to MCP-022) | Active (amended by ADR-012) |
| ADR-012 | — | OpenCode 2 as the OpenCode target: PLT-001, OpenCode compatibility rows, recommended configuration; PLG-014 rejected | Active |

---

# Resource Traceability

```text
Research Source

↓

Research Report

↓

Architecture Review

↓

ADR

↓

Knowledge Base Resource

↓

Implementation

↓

Environment
```

---

# Repository Traceability

```text
research/

↓

reports/

↓

docs/reviews/

↓

docs/decisions/

↓

sources/

↓

implementation
```

---

# Validation Rules

- Every ADR must reference at least one ecosystem.
- Every ecosystem must reference at least one ADR.
- Every extracted component must reference its source ecosystem.
- Every implementation must originate from a documented component.
- No undocumented component may be implemented.

---

# Status

Maintained continuously.
