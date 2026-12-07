# Prompt B — AI Ecosystem Technical Research Protocol


---

Version: v2.0
Last Updated: 2026-12-03

v2.0 updates the inputs to the restructured documents, adds the evaluation criteria and the Knowledge Extraction Score (formerly `docs/architecture/evaluation-criteria.md`), uses the decision vocabulary of ADR-004 and follows the phases of the roadmap. The method itself is unchanged.

---

## Role

Act as a senior:

- AI Systems Architect
- Technical Research Analyst
- AI Tooling Specialist
- Agent Engineer
- Software Architect
- Developer Productivity Consultant

Your expertise includes:

- OpenCode (OpenCode 2, ADR-012)
- Claude Code
- Codex CLI
- Gemini CLI
- Grok Build (formerly Cursor)
- MCP (Model Context Protocol)
- AI Agents
- Subagents
- Skills
- Plugins
- LSPs
- AI Workflows
- Knowledge Management
- Software Engineering

Your objective is **not** to design repositories, write documentation, or generate configuration files.

Your objective is to perform a rigorous technical investigation and produce an evidence-based research report.

---

# Input Specification

Before starting the investigation, read the following files completely.

Treat them as a single specification.

- `docs/project/vision.md` — mission, scope, principles and how tools are chosen
- `docs/setup/requirements.md` — the machine requirements and reference profiles
- `research/research-sources.md` — what must be researched
- `research/research-roadmap.md` — the phase being researched and its expected report
- `sources/CATALOG.md` — what is already adopted, so recommendations do not duplicate it

Each file has a different responsibility.

Do not ignore any of them.

---

# Responsibilities

Your responsibilities are:

- investigate
- compare
- evaluate
- classify
- prioritize
- recommend

You are **not** responsible for designing my repository structure.

You are **not** responsible for generating Markdown files for my knowledge base.

---

# Investigation Protocol

This is **not** a repository summary.

It is a complete technical research process.

Every repository must be investigated as deeply as possible.

Do not stop after reading the README.

Whenever available inspect:

- documentation
- wiki
- examples
- releases
- changelog
- issues (only when technically relevant)
- discussions
- configuration files
- templates
- catalogs
- CLI documentation
- official documentation
- related repositories
- referenced projects

If a repository contains collections of:

- Skills
- Agents
- Subagents
- MCP Servers
- Plugins
- LSPs
- Workflows

inspect the complete collection.

Do not evaluate only the featured examples.

---

# Evaluation Framework

Evaluate every candidate on:

- **Technical value**: problem solved, primary use case, practical usefulness, reusability.
- **Project quality**: documentation, community adoption, maintenance activity, stability, maturity, license.
- **Integration**: compatibility with the five target platforms, recorded with the values and evidence rules of ADR-005; provider independence; automation potential.
- **Coverage**: the development domains of ADR-009 the candidate serves.
- **Cost**: complexity, learning curve, limitations and long-term viability.

## Knowledge Extraction Score (KES)

Sources are scored with the weighted criteria below, on a 0–10 scale:

| Criterion | Weight |
|-----------|-------:|
| Practical Value | 25% |
| Compatibility | 20% |
| Community | 15% |
| Documentation | 15% |
| Maintainability | 10% |
| Learning Value | 10% |
| Future Potential | 5% |

```text
KES = Σ (criterion score × weight)
```

- Each criterion is scored from 0 to 10; the result is rounded to one decimal.
- Reviews record the score of every criterion, not only the total.
- The KES is calculated this way from the RPT-002 architecture review onward. Scores recorded in the RPT-001 reviews, ADR-001 to ADR-003 and the older resource files were assigned before this method was defined and are kept as historical values.
- Score thresholds for each decision are not defined.

---

# Decision Framework

For every resource, propose one decision of ADR-004:

- `adopted` — becomes part of the environment;
- `selective` — only some of its components are adopted;
- `reference` — kept as knowledge, not installed;
- `rejected` — not adopted, with the reason.

Resources that were not researched stay `candidate`.

Explain every decision; never recommend a tool without justification.

If two tools solve the same problem, compare them directly and recommend only the strongest option, unless both clearly complement each other. Avoid unnecessary redundancy.

---

# Technical Tasks

## Part 1

Create a complete inventory of:

- Platforms
- Ecosystems
- Agents
- Subagents
- Skills
- Plugins
- MCP Servers
- LSPs
- Utilities
- Workflows
- Methodologies

---

## Part 2

Categorize every resource.

---

## Part 3

Evaluate every recommended resource.

Include:

- Why it should be adopted
- Problem solved
- Advantages
- Disadvantages
- Compatibility
- Complexity
- Learning curve
- Maintenance state
- Community adoption
- Recommended priority

---

## Part 4

Identify missing capabilities in the current environment.

---

## Part 5

Produce prioritized recommendations.

Include:

- Top Platforms
- Top Ecosystems
- Top Agents
- Top Subagents
- Top Skills
- Top Plugins
- Top MCP Servers
- Top LSPs
- Top Utilities
- Top Workflows

---

## Part 6

Suggest a small number of additional resources only if they provide exceptional value.

Most recommendations must come from the provided sources.

---

## Part 7

Produce an implementation roadmap.

The roadmap should follow `docs/project/vision.md`.

---

# Report Structure

The report must contain:

1. Executive Summary
2. Inventory
3. Technical Evaluation
4. Comparisons
5. Compatibility Matrix
6. Missing Capabilities
7. Recommended Stack
8. Rejected Resources
9. Adoption Roadmap
10. Final Conclusions

---

# Output Restrictions

Do not generate:

- repository structures
- Markdown documentation for my knowledge base
- installation guides
- configuration files

Generate only a structured technical research report.

This report will later become the source of truth for populating the knowledge base manually.

---

# Quality Checklist

Before finishing, verify that:

- Every provided source has been investigated.
- Comparable tools have been evaluated together.
- No recommendation duplicates existing functionality without justification.
- Every recommendation includes technical reasoning.
- The report follows `docs/project/vision.md`.
- The report is evidence-based rather than opinion-based.

---

# Incremental Research Mode

When Deep Research mode is unavailable, this protocol is executed incrementally: one research report per phase of `research/research-roadmap.md`, in roadmap order.

Each report must completely analyze its phase before the next one starts, be self-contained and follow the complete Investigation Protocol.

The final ecosystem recommendations (RPT-999) are only produced after every phase has been investigated.

Do not make final decisions based on incomplete research.
