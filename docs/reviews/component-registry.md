# Component Registry

Status: Active

---

# Purpose

Summary of the decisions recorded for knowledge base resources.

The state of every resource is kept in its own file, in the YAML front matter defined by ADR-004 (`kind`, `research_status`, `decision`, `environment`, `evidence`). This registry does not repeat it: it lists only the resources with a decision other than `candidate`.

---

# Decided Resources

| ID | Resource | Decision | Evidence |
|----|----------|----------|----------|
| ECO-002 | Superpowers | adopted | ADR-001 |
| ECO-003 | ECC | selective | ADR-002 |
| ECO-001 | GStack | reference | ADR-003 |
| AGT-010 | Planner (ECC) | adopted | ADR-002, ADR-008; RPT-002 architecture review |
| AGT-011 | Code Reviewer (ECC) | adopted | ADR-002, ADR-008; RPT-002 architecture review |
| AGT-012 | TDD Guide (ECC) | adopted | ADR-002, ADR-008; RPT-002 architecture review |
| AGT-013 | Python Reviewer (ECC) | adopted | ADR-002, ADR-008; RPT-002 architecture review |
| AGT-014 | Security Reviewer (ECC) | adopted | ADR-002, ADR-008; RPT-002 architecture review |
| AGT-015 | SQL Pro (wshobson) | adopted | ADR-008; RPT-002 architecture review |
| AGT-016 | Debugger (wshobson, incident-response) | adopted | ADR-008; RPT-002 architecture review |
| AGT-017 | UI/UX Designer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-018 | Accessibility Expert (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-019 | Frontend Developer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-020 | TypeScript Reviewer (ECC) | adopted | ADR-002, ADR-008, ADR-009; RPT-002 architecture review |
| AGT-021 | AI Engineer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-022 | RAG Pipeline Reviewer (ECC) | adopted | ADR-002, ADR-008, ADR-009; RPT-002 architecture review |
| AGT-023 | ML Engineer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-024 | Data Scientist (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-025 | Data Visualization Engineer (agency-agents) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-026 | Data Engineer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-027 | Deployment Engineer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |
| AGT-028 | Mobile Developer (wshobson) | adopted | ADR-008, ADR-009; RPT-002 architecture review |

Every other resource is `candidate` until a reviewed report or an ADR supports a decision.

---

# Lifecycle

Resources follow the Resource Lifecycle in [docs/architecture/repository-workflow.md](../architecture/repository-workflow.md).

---

# Status Values

Defined in [ADR-004](../decisions/ADR-004-resource-lifecycle.md):

- `research_status`: not-researched, extracted, report-backed, reviewed, verified
- `decision`: candidate, adopted, selective, reference, rejected, superseded
- `environment`: installed, not-installed, unknown
- `kind`: component, conceptual-pattern
