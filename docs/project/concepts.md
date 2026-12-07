# Concepts

The vocabulary of the project, defined once. Replaces `docs/architecture/glossary.md`, `docs/architecture/taxonomy.md` and the ID list of `docs/architecture/conventions.md` (see [docs/README.md](../README.md), Former Locations).

---

## Component Layers

Each layer is a folder of `sources/` with one file per resource. The ID prefix identifies the layer.

| Layer | What it is | Folder | ID |
|-------|------------|--------|----|
| Platform | Application that provides AI coding capabilities (OpenCode, Claude Code, Codex CLI, Gemini CLI, Grok Build — formerly Cursor, ADR-021) | `sources/platforms/` | `PLT-NNN` |
| Ecosystem | Collection of interoperable tools and workflows (for example, Superpowers) | `sources/ecosystems/` | `ECO-NNN` |
| Agent | AI assistant with its own instructions that executes tasks; a standalone agent works without other agents or a framework (ADR-008) | `sources/agents/` | `AGT-NNN` |
| Subagent | Agent that another agent delegates one narrow task to; it works in its own context, with the tools it needs, and returns a result to the caller (ADR-019) | `sources/subagents/` | `SAG-NNN` (ADR-019) |
| Skill | Reusable capability in the Agent Skills format (`SKILL.md`), loaded on demand | `sources/skills/` | `SKL-NNN` |
| Plugin | Extension that adds behavior, tools or interface to a platform | `sources/plugins/` | `PLG-NNN` |
| Mod | Plugin that changes a platform's own interface or behavior (themes, panes, hooks on tool calls) | `sources/mods/` | `MOD-NNN` (ADR-013) |
| MCP server | Server that exposes tools or data to a platform through the Model Context Protocol | `sources/mcps/` | `MCP-NNN` |
| LSP | Language Server Protocol integration that gives code diagnostics and navigation | `sources/lsps/` | `LSP-NNN` |
| Model | Open-weight model that runs locally, or a hosted model on a free tier, usable by the target platforms | `sources/models/` | `MDL-NNN` (ADR-006) |
| Utility | Supporting tool used during development | `sources/utilities/` | `UTL-NNN` |
| Workflow | Defined sequence of steps for a kind of work | `sources/workflows/` | `WKF-NNN` |
| Methodology | Engineering method (for example, specification-driven development) | `sources/methodologies/` | `MET-NNN` |
| Prompt | Reusable prompt, prompt library or prompt pattern | `sources/prompts/` | `PRM-NNN` (ADR-016) |
| Reference | Additional technical reference: documentation, directories, reading lists, libraries used by projects | `sources/references/` | `REF-NNN` (ADR-016) |
| Learning resource | Educational material | `sources/learning/` | — |

Models are a planned layer (ADR-006 reserved, T-121).

## Other Terms

| Term | Meaning | Defined in |
|------|---------|------------|
| Resource file | One Markdown file per resource in `sources/`, with YAML front matter | [CONTRIBUTING.md](../../CONTRIBUTING.md) |
| Lifecycle fields | `research_status`, `decision`, `environment` and `kind` of a resource | ADR-004 |
| Conceptual pattern | Resource that describes an idea rather than an installable component (`kind: conceptual-pattern`) | ADR-004 |
| Compatibility value | How a resource works on each target platform (Native, Fully Compatible, Adaptable, ...) | ADR-005 |
| Documented, not tested | Compatibility taken only from documentation; nothing has been tested yet (T-104) | ADR-005 |
| Adapter | File that translates a component to a platform's format; kept next to the setup automation | ADR-005, ADR-007 |
| Development domain | One of the ten areas of development every phase covers | ADR-009 |
| Knowledge Extraction Score (KES) | Weighted 0–10 score used to evaluate a source | [research/research-protocol.md](../../research/research-protocol.md) |
| Report, review, ADR | Output of the research step, its evaluation, and a permanent decision | [how-it-works.md](./how-it-works.md) |
