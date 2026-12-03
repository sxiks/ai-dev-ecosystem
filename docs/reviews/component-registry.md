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
| SKL-001 | Karpathy Skills (Multica Collection) | adopted | ADR-010; RPT-003 architecture review |
| SKL-009 | Python Patterns (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-010 | Python Testing (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-011 | FastAPI Patterns (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-012 | API Design (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-013 | Frontend Design (Anthropic) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-014 | Web Design Guidelines (Vercel) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-015 | Accessibility (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-016 | React Best Practices (Vercel) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-017 | Webapp Testing (Anthropic) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-018 | Security Review (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-019 | Security Threat Model (OpenAI) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-020 | Semgrep Scan (Trail of Bits) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-021 | Differential Review (Trail of Bits) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-022 | MCP Builder (Anthropic) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-023 | RAG Implementation (wshobson) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-024 | LLM Evaluation (wshobson) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-025 | Frame ML Problem (Probabl) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-026 | Build ML Pipeline (Probabl) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-027 | Evaluate ML Pipeline (Probabl) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-028 | Statistical Analysis (K-Dense) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-029 | Scientific Visualization (K-Dense) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-030 | Jupyter Notebook (OpenAI) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-031 | Data Quality Frameworks (wshobson) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-032 | Airflow DAG Patterns (wshobson) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-033 | Docker Patterns (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-034 | GitHub Actions Templates (wshobson) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-035 | React Native Skills (Vercel) | adopted | ADR-009, ADR-010; RPT-003 architecture review |
| SKL-036 | Dart and Flutter Patterns (ECC) | adopted | ADR-002, ADR-009, ADR-010; RPT-003 architecture review |
| SKL-006 | Caveman Skills | reference | ADR-010; RPT-003 architecture review |
| SKL-007 | Prompt Master Skills | reference | ADR-010; RPT-003 architecture review |
| PLG-001 | Claude Official Plugins | selective | ADR-011; RPT-004 architecture review |
| PLG-002 | Claude Mem | reference | ADR-011; RPT-004 architecture review |
| PLG-003 | CC Safety Net | adopted | ADR-011; RPT-004 architecture review |
| PLG-004 | Plannotator | adopted | ADR-011; RPT-004 architecture review |
| PLG-005 | Agent Notifications | adopted | ADR-011; RPT-004 architecture review |
| PLG-006 | token-weather (Claude Code mod) | adopted | ADR-011; RPT-004 architecture review |
| PLG-007 | blast-radius (Claude Code mod) | adopted | ADR-011; RPT-004 architecture review |
| PLG-008 | replay-theater (Claude Code mod) | adopted | ADR-011; RPT-004 architecture review |
| PLG-009 | Flightdeck (Claude Code mod) | adopted | ADR-011; RPT-004 architecture review |
| PLG-010 | Filetree (Claude Code mod) | adopted | ADR-011; RPT-004 architecture review |
| PLG-011 | Theme Examples (Claude Code desktop) | adopted | ADR-011; RPT-004 architecture review |
| PLG-012 | OpenCode Quota | adopted | ADR-011; RPT-004 architecture review |
| PLG-013 | OpenCode Dir Tree TUI | adopted | ADR-011; RPT-004 architecture review |
| PLG-014 | OpenCode Light Themes | rejected | ADR-012 (adopted by ADR-011, rejected on 2026-12-03) |
| PLG-015 | Pyright LSP (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| PLG-016 | TypeScript LSP (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| PLG-017 | Security Guidance (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| PLG-018 | Hookify (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| PLG-019 | CLAUDE.md Management (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| PLG-020 | Session Report (official plugin) | adopted | ADR-011; RPT-004 architecture review |
| MCP-004 | Sequential Thinking MCP | adopted | ADR-011; RPT-004 architecture review |
| MCP-005 | Playwright MCP | adopted | ADR-011; RPT-004 architecture review |
| MCP-006 | Context7 MCP | adopted | ADR-011; RPT-004 architecture review |
| MCP-007 | GitHub MCP | adopted | ADR-011; RPT-004 architecture review |
| MCP-012 | Filesystem MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-013 | Git MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-014 | Chrome DevTools MCP | adopted | ADR-011; RPT-004 architecture review |
| MCP-015 | MCP Toolbox for Databases | adopted | ADR-011; RPT-004 architecture review |
| MCP-016 | DuckDB / MotherDuck MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-017 | Jupyter MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-018 | dbt MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-019 | Semgrep MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-020 | Docker MCP Gateway | adopted | ADR-011; RPT-004 architecture review |
| MCP-021 | Kubernetes MCP Server | adopted | ADR-011; RPT-004 architecture review |
| MCP-022 | Mobile MCP | adopted | ADR-011; RPT-004 architecture review |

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
