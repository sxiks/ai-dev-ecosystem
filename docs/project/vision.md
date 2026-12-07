# Vision

What this project is for, what it covers and how it chooses tools. Every other document builds on this one.

Version: v2.0 · Last Updated: 2026-12-03 · Replaces `research/research-context.md` v1.3 and `research/research-goals.md` v2.2 (see [docs/README.md](../README.md), Former Locations).

---

## Mission

Build a complete, maintainable and reproducible AI-assisted development environment, and keep the knowledge behind every choice.

The project does three things, in this order:

1. **Research** is exhaustive: every relevant resource is investigated before anything is recommended. Recommendations come after research, never before.
2. **Decisions** are selective: the goal is the smallest set of high-quality tools that together form a complete environment, not the largest collection. Numerical limits in an ADR apply to adoption, never to research or documentation.
3. **Setup** is the end goal: what is adopted is installed and configured by this repository's setup automation (ADR-007), once each step has been tested.

## Desired End State

Starting from a clean Linux installation:

```text
git clone  →  bootstrap  →  automatic installation  →  ready-to-use AI workstation
```

| Part | Responsible for |
|------------|-----------------|
| System setup (outside this project) | Operating system: packages, dotfiles, desktop and terminal environment |
| `ai-dev-ecosystem` (this one; formerly `ai-knowledge-base`) | AI platforms and adopted components: research, decisions, platform organization (ADR-005) and setup automation (ADR-007) |

The setup automation is not implemented yet (T-125). Current progress: [docs/setup/README.md](../setup/README.md).

## Who It Is For

Developers on Linux who want a reproducible, AI-assisted environment, from learners (Python, HTML, CSS, JavaScript; AI engineering, machine learning, data analysis, software engineering) to working developers. The environment must support daily development, AI-assisted programming, code review, specification-driven development, automation and knowledge management.

## Scope

| Dimension | Coverage | Decision |
|-----------|----------|----------|
| Platforms | OpenCode (OpenCode 2), Claude Code, Codex CLI, Gemini CLI and Grok Build (formerly Cursor, ADR-021). All five are compatibility targets with the same priority; OpenCode is the current primary platform, and any of them may become primary. | ADR-005, ADR-012 |
| Development domains | Backend, UI/UX design (web pages and applications), frontend, cybersecurity, AI engineering, machine learning, data analysis, data engineering, DevOps and infrastructure, and mobile. Every research phase from Phase 3 onward covers all ten domains for its layer, or records that a domain has no suitable component. | ADR-009 |
| Component layers | Platforms, ecosystems, agents, subagents, skills, plugins (including mods), MCP servers, LSPs, utilities, workflows, methodologies and models. Definitions: [concepts.md](./concepts.md). | ADR-004 |

There is no predefined limit on how many resources are documented: every resource with meaningful technical value is recorded, and the knowledge base keeps growing as new resources appear.

## Principles

| Prefer | Avoid |
|--------|-------|
| Simplicity | Over-engineering and unnecessary complexity |
| Reproducibility and automation | Manual, undocumented steps |
| Provider independence | Vendor lock-in |
| Reusability across platforms | Duplicate tools and overlapping functionality |
| Active maintenance and good documentation | Unmaintained or abandoned projects |
| Long-term maintainability and scalability | Tools that overlap with installed capabilities without a clear improvement |
| One place for every fact | Duplicated knowledge |

## How Tools Are Chosen

When several tools solve the same problem, they are compared directly, and the order of preference is:

1. Reusable across several AI platforms.
2. Provider-agnostic.
3. CLI-first.
4. Open source.
5. Actively maintained.
6. Well documented.
7. Modular.
8. Easy to automate.
9. Integrated with Git-based workflows.
10. Scalable in the long term.

Every recommendation is backed by technical evidence. The evaluation method (criteria, weights and the Knowledge Extraction Score) is defined in [research/research-protocol.md](../../research/research-protocol.md) (Evaluation); the decision vocabulary is defined in ADR-004.

## Success Criteria

The repository:

- covers the AI engineering ecosystem as broadly as practical;
- preserves every architectural decision and the evaluation behind it;
- supports the five target platforms;
- sets up the adopted environment reproducibly;
- remains maintainable as the ecosystem evolves, without duplicated knowledge.
