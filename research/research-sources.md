# AI Research Sources

> Master research dataset for evaluating AI development platforms, ecosystems, agents, skills, plugins, MCPs, LSPs, workflows and engineering methodologies.


---

Version: v2.6
Last Updated: 2026-12-07

---


# Objective

This document is the primary input for **Prompt B**.

Its purpose is to provide every source that should be investigated before recommending any tool for my AI development ecosystem.

This document **does not contain recommendations**.

It only defines what must be researched.

---

# Research Context

Current environment:

- Linux
- desktop

Terminal ecosystem:

- terminal
- multiplexer
- file manager
- Bash
- Git interface

Programming background:

- Python
- HTML
- CSS
- JavaScript

Current primary platform:

- OpenCode

Target platforms (same compatibility priority; any of them may become the primary platform):

- OpenCode
- Claude Code
- Codex CLI
- Gemini CLI
- Grok Build (formerly Cursor, ADR-021)

Long-term goals:

- AI Engineering
- Data Analysis
- Machine Learning
- Software Engineering

---

# Research Priorities

Priority 1 (Critical)

Core platforms and ecosystems.

Priority 2 (High)

Agents, Skills and MCPs.

Priority 3 (Medium)

Plugins, utilities and supporting tools.

Priority 4 (Optional)

Experimental projects.

---

# Evaluation Requirements

Every recommendation must explain:

- Why it should be adopted.
- What problem it solves.
- Advantages.
- Disadvantages.
- Complexity.
- Learning curve.
- Community adoption.
- Maintenance status.
- Documentation quality.
- Compatibility with:
  - OpenCode
  - Claude Code
  - Codex CLI
  - Gemini CLI
  - Grok Build (formerly Cursor)
- Whether it is reusable across multiple platforms.
- Recommended adoption priority.

---

# Existing Environment

Avoid recommending tools that duplicate existing functionality unless they clearly provide substantial improvements.

---

# Sources

---

# Platforms

## OpenCode 2 documentation

Documentation

https://opencode.ai/docs/migrate-v1/

https://opencode.ai/docs/permissions/

https://opencode.ai/docs/lsp/

https://opencode.ai/v2/docs/build/plugins/migrate-v1

Notes

Official OpenCode 2 documentation consulted on 2026-12-03 for ADR-012 (PLT-001).

---

# Ecosystems

## GStack

Priority: Critical

Repository

https://github.com/garrytan/gstack

Notes

Research the complete ecosystem.

Determine whether it should become the architectural foundation.

---

## Superpowers

Priority: Critical

Repository

https://github.com/obra/superpowers

Notes

Analyze every available module.

Compare directly against GStack.

---

## ECC

Priority: High

Repository

https://github.com/affaan-m/ECC

Notes

Determine whether it complements or replaces any functionality provided by GStack or Superpowers.

---

# Plugins

## Claude Official Plugins

Priority: High

Repository

https://github.com/anthropics/claude-plugins-official

---

## Claude Mem

Priority: High

Repository

https://github.com/thedotmack/claude-mem

---

## Codex Plugin for Claude Code

Priority: High

Repository

https://github.com/openai/codex-plugin-cc

Notes

Official OpenAI plugin that runs Codex from inside Claude Code (review and task delegation). Requires a ChatGPT plan (the free plan included) or an OpenAI API key. Relevant to cross-platform workflows (Claude Code and Codex CLI). Intake 2026-12-01.

Reference (RPT-004); resource file PLG-028 added on 2026-12-07.

---

## Claude Octopus

Priority: Low

Repository

https://github.com/nyldn/claude-octopus

Notes

MIT. Plugin that consults several model providers for reviews and research; its agents are general roles. Phase 4 candidate. Intake 2026-12-02.

Reference (RPT-004); resource file PLG-027 added on 2026-12-07.

---

## Claude Code Playground (mods)

Repository

https://github.com/anthropics/claude-code-playground

Notes

Apache 2.0. Anthropic's sample mods (`token-weather`, `blast-radius`, `replay-theater`), shared as is. Intake 2026-12-02 (RPT-004).

---

## Awesome Claude Code Mods (catalogue)

Repository

https://github.com/karanb192/awesome-claude-code-mods

Notes

CC0 list with scan data of thousands of mods (events, calls, drawing, license, access level). Discovery source. Intake 2026-12-02 (RPT-004).

---

## Awesome Claude Code Mods (starter library)

Repository

https://github.com/whyashthakker/awesome-claude-code-mods

Notes

MIT. Starter library of community mods. Discovery source. Intake 2026-12-02 (RPT-004).

---

## Claude Code Mods (hamzafer)

Repository

https://github.com/hamzafer/claude-code-mods

Notes

MIT. Collection of mods and themes. Discovery source. Intake 2026-12-02 (RPT-004).

---

## Awesome OpenCode

Repository

https://github.com/awesome-opencode/awesome-opencode

Notes

CC0. List of OpenCode plugins, themes, agents and projects. Discovery source. Intake 2026-12-02 (RPT-004).

---

## CC Safety Net

Repository

https://github.com/kenryu42/claude-code-safety-net

Notes

MIT. Destructive command and secret guard for several coding CLIs. Adopted (MOD-001). Intake 2026-12-02 (RPT-004).

---

## Plannotator

Repository

https://github.com/backnotprop/plannotator

Notes

MIT or Apache 2.0. Plan and code review interface for several coding agents. Adopted (MOD-002). Intake 2026-12-02 (RPT-004).

---

## Agent Notifications

Repository

https://github.com/777genius/agent-notifications

Notes

GPL-3.0. Desktop notifications for several coding agents. Adopted (MOD-003). Intake 2026-12-02 (RPT-004).

---

## Claude Flightdeck

Repository

https://github.com/scasella/claude-flightdeck

Notes

MIT. Session dashboard mod. Adopted (MOD-007). Intake 2026-12-02 (RPT-004).

---

## Claude Code Filetree

Repository

https://github.com/data-goblin/claude-code-filetree

Notes

MIT. File tree mod. Adopted (MOD-008). Intake 2026-12-02 (RPT-004).

---

## OpenCode Quota

Repository

https://github.com/slkiser/opencode-quota

Notes

MIT. Adopted (MOD-010). Intake 2026-12-02 (RPT-004).

---

## OpenCode Dir Tree TUI

Repository

https://github.com/aihaipeng/opencode-dir-tree-tui

Notes

MIT. Adopted (MOD-011). Intake 2026-12-02 (RPT-004).

---

## OpenCode Light Themes

Repository

https://github.com/fatihtoprakk/opencode-light-themes

Notes

MIT. Adopted (MOD-012) on 2026-12-02; rejected on 2026-12-03 (ADR-012): OpenCode 1 theme format. Intake 2026-12-02 (RPT-004).

---

## Claude Code mods (Nate Herk)

Repository

https://github.com/nateherkai/claude-code-mods

Notes

MIT. Four mods: Recording Mode (MOD-014), Collision Guard (MOD-015), Goal Meter (MOD-016) adopted; Cache Keeper (MOD-021) reference. Intake 2026-12-03 (RPT-004, Iteration 2).

---

## Claude Code mods (hamzafer)

Repository

https://github.com/hamzafer/claude-code-mods

Notes

MIT. 31 mods. Adopted: secret-guard (MOD-013), mission-control (MOD-017), usage-meter (MOD-018), md-preview (MOD-019). Reference: MOD-022 to MOD-029. Excluded: franchise themes, games and media, mods tied to OpenAI or external accounts, prayer-times. Intake 2026-12-03 (RPT-004, Iteration 2).

---

## Ponytail

Repository

https://github.com/DietrichGebert/ponytail

Notes

MIT. Cross-environment minimalism ruleset. Selective (MOD-020). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## CLI-Anything

Repository

https://github.com/HKUDS/CLI-Anything

Notes

Apache-2.0. Generates CLIs and skills from source code. Adopted (PLG-021). Guide received from the maintainer on 2026-12-03. Intake 2026-12-03 (RPT-004, Iteration 2).

---

## AgentReach

Repository

https://github.com/bojieli/agentreach

Notes

MIT. Remote execution over SSH for local agents. Adopted (PLG-022). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## Agent-Reach (Panniantong)

Repository

https://github.com/Panniantong/Agent-Reach

Notes

MIT. Web and social media access with the user's sessions. Reference (PLG-023). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## envsitter-guard

Repository

https://github.com/boxpositron/envsitter-guard

Notes

MIT. OpenCode 2 plugin that blocks reading `.env` files; OpenCode equivalent of MOD-013. Not reviewed. Intake 2026-12-03 (RPT-004, Iteration 2).

---

# MCP Servers

Baseline: MCP servers already installed in the workstation (`docs/setup/workstation.md`). Additional MCP sources are added here before Phase 4 starts.

## Context7

Repository

https://github.com/upstash/context7

---

## GitHub MCP Server

Repository

https://github.com/github/github-mcp-server

---

## Playwright MCP

Repository

https://github.com/microsoft/playwright-mcp

---

## Sequential Thinking

Repository

https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking

---

## Filesystem

Repository

https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem

Notes

Installed with an open issue (`docs/setup/workstation.md`).

---

## Engran

Custom MCP (`docs/setup/workstation.md`). Repository not documented.

---

## Obscura

Repository

https://github.com/h4ckf0r0day/obscura

Notes

Headless browser written in Rust, compatible with Puppeteer and Playwright through the Chrome DevTools Protocol, with a built-in MCP server. Overlaps with Playwright MCP. Its stealth mode and sponsored proxies conflict with the terms of many sites: evaluate only for legitimate automation and testing. Intake 2026-12-01.

Adopted on 2026-12-07 by the maintainer as MCP-030 (standard build without stealth); before that a reference without a resource file (RPT-004).

---

## MCP Reference Servers (Git)

https://github.com/modelcontextprotocol/servers/tree/main/src/git

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Chrome DevTools MCP

https://github.com/ChromeDevTools/chrome-devtools-mcp

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## MCP Toolbox for Databases

https://github.com/googleapis/genai-toolbox

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## DuckDB / MotherDuck MCP

https://github.com/motherduckdb/mcp-server-motherduck

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Jupyter MCP

https://github.com/datalayer/jupyter-mcp-server

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## dbt MCP

https://github.com/dbt-labs/dbt-mcp

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Semgrep MCP

https://github.com/semgrep/semgrep/tree/develop/cli/src/semgrep/mcp

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Docker MCP Gateway

https://github.com/docker/mcp-gateway

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Kubernetes MCP

https://github.com/containers/kubernetes-mcp-server

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## Mobile MCP

https://github.com/mobile-next/mobile-mcp

Notes

Adopted in RPT-004 (ADR-011). Intake 2026-12-02.

---

## ThinkUI

Website

https://thinkui.xyz

Notes

Hosted MCP server and skill, freemium. Reference (MCP-023). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## 21st.dev Magic MCP

Repository

https://github.com/21st-dev/magic-mcp

Notes

MIT client; needs a 21st.dev API key. Reference (MCP-024). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## Bencho

Website

https://bencho.dev

Notes

MIT free blocks; MCP server only in the paid plan. Reference (MCP-025). Intake 2026-12-03 (RPT-004, Iteration 2).

---

# Agents

## Agency Agents

Priority: High

Repository

https://github.com/msitarzewski/agency-agents

---

## Multica

Priority: High

Repository

https://github.com/multica-ai/multica

Notes

Multica License since 2026-04-08: Apache 2.0 plus conditions (no hosted service for third parties without a commercial license, branding must be kept) and commercial-only `ee/` directories. Not an OSI-approved license. Rejected in the architecture review of RPT-002 (2026-12-02).

---

## Ruflo

Priority: High

Repository

https://github.com/ruvnet/ruflo

---

## All Deploy

Priority: Medium

Repository

https://github.com/Hainrixz/all-deploy

---

## The Architect

Priority: High

Repository

https://github.com/Hainrixz/the-architect

---

## Cyber Neo

Priority: Medium

Repository

https://github.com/Hainrixz/cyber-neo

---

## wshobson/agents

Priority: High

Repository

https://github.com/wshobson/agents

Notes

MIT. Plugins, agents, skills and commands written once in the Claude Code plugin format; adapters generate the files for Codex CLI, Cursor, OpenCode, Antigravity, GitHub Copilot and Pi. Reference for the adapters of ADR-005 and T-125. Intake 2026-12-02 (T-120).

---

## Awesome Claude Code Subagents (VoltAgent)

Priority: Medium

Repository

https://github.com/VoltAgent/awesome-claude-code-subagents

Notes

MIT. 161+ subagents in 10 categories, built from one template; many depend on its `context-manager` agent. Intake 2026-12-02 (T-120). Re-checked 2026-12-07 (RPT-014, `ed74d11`): 166 agents; only 15 reference `context-manager`; SAG-023 Docs Drift Editor adopted.

---

## Claude Code Subagents (0xfurai)

Priority: Low

Repository

https://github.com/0xfurai/claude-code-subagents

Notes

MIT. 139 technology experts (frameworks, languages, databases), no role agents; every agent pins one Claude model. Reference for stack-specific prompts. Intake 2026-12-02 (T-120).

---

## Build with Claude (davepoon)

Priority: Medium

Repository

https://github.com/davepoon/claude-code-subagents-collection

Notes

MIT. Claude Code plugin marketplace (agents, commands, hooks, skills, MCP servers); most of its 269 entries come from other repositories. Intake 2026-12-02 (T-120).

---

## OpenAgentsControl

Priority: Medium

Repository

https://github.com/darrenhinde/OpenAgentsControl

Notes

MIT. OpenCode-native agents with approval gates and permission rules; the current version targets OpenCode 1 and a rewrite is announced. Out of scope until it supports OpenCode 2 (ADR-012). Intake 2026-12-02 (T-120).

---

## Pentest AI Agents

Priority: Low

Repository

https://github.com/0xSteph/pentest-ai-agents

Notes

MIT. 50 offensive security subagents with a shared scope guard. Reference only: offensive security is outside the development scope (RPT-002, Iteration 3). Intake 2026-12-02.

---


# Skills

## Andrej Karpathy Skills

Priority: High

Repository

https://github.com/multica-ai/andrej-karpathy-skills

---

## Caveman

Priority: High

Repository

https://github.com/JuliusBrussee/caveman

---

## Prompt Master

Priority: High

Repository

https://github.com/nidhinjs/prompt-master

Documentation

https://www.tododeia.com/community/prompt-master

---

## Replica

Priority: Medium

Repository

https://github.com/Jakeschincariol/replica-skill

Notes

Eleven skills (MIT) that guide the clean-room recreation of an existing app's features: recon, architect, design, build, backend, test, diff, entrepreneur, brand, launch and deploy. Uses the `SKILL.md` format. It copies behavior, not code, logos or content; every use must still respect the original's trademarks and terms, and the review-reading skill may conflict with app store terms. Parts of the flow assume external services (Stripe, Resend, Postgres). Intake 2026-12-01.

---

## ux-skill

Priority: Medium

Repository

https://github.com/Laith0003/ux-skill

Notes

MIT. Design engine (Python package, offline) with commands and five agents that call it; works with several coding tools. Phase 3 candidate for the UI/UX design domain (ADR-009). Intake 2026-12-02.

---

## Anthropic Skills

Repository

https://github.com/anthropics/skills

Notes

Apache 2.0 per skill. Official skills (design, documents, MCP, testing). Three selected in RPT-003. Intake 2026-12-02.

---

## OpenAI Skills

Repository

https://github.com/openai/skills

Notes

Per-skill licenses: Apache 2.0 for most; the Figma and Notion skills carry their own terms. Two selected in RPT-003. Intake 2026-12-02.

---

## Vercel Agent Skills

Repository

https://github.com/vercel-labs/agent-skills

Notes

MIT. React, React Native and web interface guidelines. Three selected in RPT-003. Intake 2026-12-02.

---

## Trail of Bits Skills

Repository

https://github.com/trailofbits/skills

Notes

CC BY-SA 4.0. Security review, static analysis and fuzzing. Two selected in RPT-003 under the license rule of ADR-010. Intake 2026-12-02.

---

## Probabl Skills

Repository

https://github.com/probabl-ai/skills

Notes

BSD 3-Clause. Machine learning methodology with scikit-learn, with evals. Three selected in RPT-003. Intake 2026-12-02.

---

## Scientific Agent Skills (K-Dense)

Repository

https://github.com/K-Dense-AI/scientific-agent-skills

Notes

MIT. Scientific and data analysis skills. Two selected in RPT-003. Intake 2026-12-02.

---

## Kilo Skills

Repository

https://github.com/Kilo-Org/skills

Notes

MIT. Data investigation and notebooks. Reference. Intake 2026-12-02.

---

## Awesome Agent Skills (VoltAgent)

Repository

https://github.com/VoltAgent/awesome-agent-skills

Notes

MIT. Directory of skills; discovery source, not a component. Intake 2026-12-02.

---

## Impeccable

Repository

https://github.com/pbakaus/impeccable

Notes

Apache-2.0. Adopted (SKL-037). Intake 2026-12-03 (RPT-003, Iteration 2).

---

## ibelick skills

Repository

https://github.com/ibelick/skills

Notes

MIT. Adopted: SKL-038 to SKL-042. Registry and CLI: https://github.com/ibelick/ui-skills. Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Emil Kowalski skills

Repository

https://github.com/emilkowalski/skills

Notes

MIT. Adopted: SKL-043 to SKL-046. Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Uizze

Repository

https://github.com/uizze/uizze

Notes

MIT skills; commercial connector. Adopted: anti-ui-slop (SKL-047). Reference: SKL-051. Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Taste Skill

Repository

https://github.com/Leonxlnx/taste-skill

Notes

MIT. Reference (SKL-048). Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Interface Design

Repository

https://github.com/Dammyjay93/interface-design

Notes

MIT. Reference (SKL-049). Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Hallmark

Repository

https://github.com/Nutlope/hallmark

Notes

MIT. Reference (SKL-050). Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Stageshow

Repository

https://github.com/benjitaylor/skills

Notes

No license file. Rejected (ADR-010). Intake 2026-12-03 (RPT-003, Iteration 2).

---

## Council Review (ngmeyer/skills)

Repository

https://github.com/ngmeyer/skills

Notes

MIT. Collection of eleven skills; council-review adopted (SKL-052). Intake 2026-12-03 (RPT-003, section I2.1).

---

## LLM Council (Pawan028)

Repository

https://github.com/Pawan028/llm-council

Notes

MIT. Reference (SKL-053). Intake 2026-12-03 (RPT-003, section I2.1).

---

## LLM Council (aiwithremy)

Repository

https://github.com/aiwithremy/claude-skills-llm-council

Notes

No license file. Rejected (ADR-010); replaced by SKL-052. Intake 2026-12-03 (RPT-003, section I2.1).

---

## The Elements of Style (obra)

https://github.com/obra/the-elements-of-style

Notes

Public domain. Adopted (SKL-058). Researched 2026-12-04 (RPT-009).

---

## humanizer

https://github.com/blader/humanizer

Notes

MIT. Reference (SKL-062). Researched 2026-12-04 (RPT-009).

---

## Vale

https://github.com/errata-ai/vale

Notes

MIT. Adopted (UTL-028). Researched 2026-12-04 (RPT-009).

---

## markdownlint-cli2

https://github.com/DavidAnson/markdownlint-cli2

Notes

MIT. Adopted (UTL-029). Researched 2026-12-04 (RPT-009).

---

## Anthropic skills: doc-coauthoring

https://github.com/anthropics/skills

Notes

No license file. Reference (SKL-063). Researched 2026-12-04 (RPT-009).

---

# Engineering Resources

## MarkItDown

https://github.com/microsoft/markitdown

Notes

MIT. Adopted (UTL-001). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## OpenSpec

https://github.com/Fission-AI/OpenSpec

Notes

MIT. Selective (MET-004). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## AI Engineering Hub

https://github.com/patchy631/ai-engineering-hub

Notes

MIT. Reference (UTL-004). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## GSD Core

https://github.com/open-gsd/gsd-core

Notes

MIT. Reference (MET-006). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## Scrapling

https://github.com/d4vinci/Scrapling

Notes

BSD-3-Clause. Selective (UTL-002). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## Claude Code Security Review

https://github.com/anthropics/claude-code-security-review

Notes

MIT. Reference (UTL-008). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## Security Harness

Repository

https://github.com/dmdhrumilmistry/security-harness

Notes

MIT. Application security review harness with six chained agents (recon, threat model, hunting, chaining, verification, reporting) for Claude Code and Gemini CLI. Phase 5 comparison with cyber-neo and `security-reviewer`. Intake 2026-12-02.

---

## Spec Kit

https://github.com/github/spec-kit

Notes

MIT. Reference (MET-005; supersedes UTL-003). Researched 2026-12-03 (RPT-005, Iteration 1).

---

## Screenshot to Code

https://github.com/abi/screenshot-to-code

Converts screenshots, mockups and recordings into frontend code. Requires an OpenAI, Anthropic or Gemini API key; the project discourages local Ollama models because of their quality. Intake 2026-12-01.

---

## SkillSpector

Repository

https://github.com/NVIDIA/SkillSpector

Notes

Apache-2.0. Security scanner for agent skills. Adopted (UTL-006). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## FreeLLMAPI

Repository

https://github.com/tashfeenahmed/freellmapi

Notes

MIT. Gateway over free model tiers. Reference (UTL-007); Models layer pending (T-121). Intake 2026-12-03 (RPT-004, Iteration 2).

---

## Pyright

https://github.com/microsoft/pyright

Notes

MIT. Adopted (LSP-001). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## typescript-language-server

https://github.com/typescript-language-server/typescript-language-server

Notes

MIT. Adopted (LSP-002). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## bash-language-server

https://github.com/bash-lsp/bash-language-server

Notes

MIT. Adopted (LSP-003). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## yaml-language-server

https://github.com/redhat-developer/yaml-language-server

Notes

MIT. Adopted (LSP-004). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## Dart SDK analyzer

https://github.com/dart-lang/sdk

Notes

BSD-3-Clause. Adopted (LSP-005). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## Ruff

https://github.com/astral-sh/ruff

Notes

MIT. Adopted (UTL-009). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## ESLint

https://github.com/eslint/eslint

Notes

MIT. Adopted (UTL-010). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## SQLFluff

https://github.com/sqlfluff/sqlfluff

Notes

MIT. Adopted (UTL-011). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## ShellCheck

https://github.com/koalaman/shellcheck

Notes

GPL-3.0. Adopted (UTL-012). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## Hadolint

https://github.com/hadolint/hadolint

Notes

GPL-3.0. Adopted (UTL-013). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## actionlint

https://github.com/rhysd/actionlint

Notes

MIT. Adopted (UTL-014). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## yamllint

https://github.com/adrienverge/yamllint

Notes

GPL-3.0. Adopted (UTL-015). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## Gitleaks

https://github.com/gitleaks/gitleaks

Notes

MIT. Adopted (UTL-016). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## nbQA

https://github.com/nbQA-dev/nbQA

Notes

MIT. Adopted (UTL-017). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## Claude Code LSPs (boostvolt)

https://github.com/boostvolt/claude-code-lsps

Notes

MIT. Selective (PLG-024). Researched 2026-12-03 (RPT-005, Iteration 2).

---

## MCP language server bridges

https://github.com/isaacphi/mcp-language-server, https://github.com/jgoz/cli-lsp-client, https://github.com/YZTangent/lsmcp

Notes

Not adopted: unmaintained or without a license (RPT-005, section I2.2). Researched 2026-12-03 (RPT-005, Iteration 2).

---

# Documentation

## Skills.sh

https://www.skills.sh/

Research the complete documentation.

Notes

Researched in RPT-003 (2026-12-02): Vercel's directory and leaderboard of skill packages, installed with the `skills` CLI (https://github.com/vercel-labs/skills). The CLI is a candidate installation route for the setup automation (T-125).

---

# OpenAI

## API Documentation

https://developers.openai.com/api/reference/overview

Research features that may improve AI coding workflows on the target platforms.

Notes

Reference (REF-005); OpenAI Docs MCP and skill selective (MCP-027, SKL-055). Researched 2026-12-03 (RPT-006).

---

# Additional References

## Trending GitHub Resources

https://app.notion.com/p/10-Fastest-Growing-GitHub-Repositories-This-Week-384a0746d23780db836cfa280369e06f

Identify repositories relevant to this ecosystem.

Ignore unrelated projects.

Notes

Not reachable from the research environment; can be sent as text (RPT-006).

---

## Awesome Claude

https://awesomeclaude.ai/

Curated directory of the Claude and Claude Code ecosystem (MCP servers, skills, guides), maintained by Webfuse. Discovery source, not a component. Alias: "Awesome Claude Code" (also https://github.com/hesreallyhim/awesome-claude-code). Intake 2026-12-01. Reference (REF-002); list at https://github.com/webfuse-com/awesome-claude. Researched 2026-12-03 (RPT-006). Awesome Claude Code: reference (REF-003), CC BY-NC-ND.

---

## prompts.chat

https://github.com/f/prompts.chat

Open-source prompt library (CC0), self-hostable, with a Claude Code plugin and an MCP server. Intake 2026-12-01. Reference (PRM-001). Researched 2026-12-03 (RPT-006).

---

## Post-mortems

https://github.com/danluu/post-mortems

Curated list of real incident post-mortems. Engineering reference. Intake 2026-12-01. Reference (REF-004); no license file. Researched 2026-12-03 (RPT-006).

---

## shadcn/ui

Repository

https://github.com/shadcn-ui/ui

Notes

MIT. Component library with skills. Skill adopted (SKL-054), MCP server adopted (MCP-026). Researched 2026-12-03 (RPT-006). Recorded as a Phase 6 candidate on intake 2026-12-03 (RPT-004, Iteration 2).

---

## Lucide

Repository

https://github.com/lucide-icons/lucide

Notes

ISC. Icon library. Reference (REF-001). Researched 2026-12-03 (RPT-006). Recorded as a Phase 6 candidate on intake 2026-12-03 (RPT-004, Iteration 2).

---

# Alternative Coding Agents (platform candidates)

Open-source coding agents that are alternatives to the target platforms. Researching them does not change ADR-005: whether any of them becomes a target platform is decided after their evaluation (T-124). Repository activity checked on 2026-12-01.

## DeepSeek Harness

Repository

https://github.com/deepseek-ai/deepseek-harness

Notes

MIT. Agent runtime where models, tools, skills, sessions and the agent loop are plugins; works with local or hosted models. Developer preview with expected breaking changes. Intake 2026-12-01. Reference (PLT-013). Researched 2026-12-04 (RPT-008).

---

## goose

Repository

https://github.com/block/goose

Notes

Apache-2.0. Agent with a desktop app and CLI, built on reusable Rust components; part of the Agentic AI Foundation at the Linux Foundation. Reference (PLT-007). Researched 2026-12-04 (RPT-008).

---

## Pi

Repository

https://github.com/badlogic/pi-mono

Notes

MIT. Minimal, extensible agent harness (extensions, skills, prompt templates); no built-in subagents or plan mode by design. Reference (PLT-009). Researched 2026-12-04 (RPT-008).

---

## OpenHands

Repository

https://github.com/All-Hands-AI/OpenHands

Notes

MIT. Coding agent plus Agent Canvas, a self-hosted control center that also runs Claude Code, Codex, Gemini CLI, Pi and OpenCode. Also listed under Development Environments. Reference (PLT-010). Researched 2026-12-04 (RPT-008).

---

## Qwen Code

Repository

https://github.com/QwenLM/qwen-code

Notes

Apache-2.0. Terminal coding agent from the Qwen team. Selective (PLT-006). Researched 2026-12-04 (RPT-008).

---

## Mistral Vibe

Repository

https://github.com/mistralai/mistral-vibe

Notes

Apache-2.0. Terminal coding agent from Mistral AI. Reference (PLT-008). Researched 2026-12-04 (RPT-008).

---

## Kimi CLI

Repository

https://github.com/MoonshotAI/kimi-cli

Notes

Apache-2.0. Terminal coding agent from Moonshot AI. Reference (PLT-014). Researched 2026-12-04 (RPT-008).

---

## Cline

Repository

https://github.com/cline/cline

Notes

Apache-2.0. Coding agent for the editor (VS Code family). Reference (PLT-012). Researched 2026-12-04 (RPT-008).

---

## Kilo Code

Repository

https://github.com/Kilo-Org/kilocode

Notes

MIT. Coding agent for the editor. Reference (PLT-011). Researched 2026-12-04 (RPT-008).

---

## Aider

Repository

https://github.com/Aider-AI/aider

Notes

Apache-2.0. Terminal pair-programming agent. Reduced activity: last commit on 2026-05-22. Reference (PLT-015). Researched 2026-12-04 (RPT-008).

---

## Roo Code

Repository

https://github.com/RooCodeInc/Roo-Code

Notes

Apache-2.0. Coding agent for the editor. Reduced activity: last commit on 2026-05-15. Reference (PLT-016). Researched 2026-12-04 (RPT-008).

---

# Development Environments (ADE/IDE)

Applications that run and coordinate several coding agents (agentic development environments). They are researched in Phase 5 and are the basis of the setup guides (T-123).

## Orca

Repository

https://github.com/stablyai/orca

Notes

MIT. Runs any terminal coding agent (including the five target platforms and DeepSeek Harness) in parallel, each in its own git worktree; uses the user's own subscriptions, tracks usage and switches accounts; remote worktrees over SSH. Collects anonymous telemetry (opt-out). Intake 2026-12-01. Adopted (UTL-023). Researched 2026-12-04 (RPT-008).

---

## Emdash

Repository

https://github.com/generalaction/emdash

Notes

Apache-2.0. Desktop app that runs Claude Code, Codex, OpenCode and other agents in parallel git worktrees, locally or over SSH. Adopted (UTL-022). Researched 2026-12-04 (RPT-008).

---

## Xum (formerly Mux)

Repository

https://github.com/coder/mux

Notes

AGPL-3.0. Coding agent multiplexer from Coder with isolated workspaces (local, git worktree or SSH). Reference (UTL-025). Researched 2026-12-04 (RPT-008).

---

## Claude Squad

Repository

https://github.com/smtg-ai/claude-squad

Notes

AGPL-3.0. Terminal manager for several coding agents in separate workspaces. Selective (UTL-024). Researched 2026-12-04 (RPT-008).

---

## opcode

Repository

https://github.com/winfunc/opcode

Notes

AGPL-3.0. Desktop interface for Claude Code only. Reference (UTL-026). Researched 2026-12-04 (RPT-008).

---

## Open Design

Repository

https://github.com/nexu-io/open-design

Notes

Apache-2.0. Open-source alternative to Claude Design: local design workspace that drives existing coding agents (OpenCode, Claude Code, Codex and others). UI/UX design domain (ADR-009); evaluated with the development environments (T-124). Intake 2026-12-02. Reference (UTL-027). Researched 2026-12-04 (RPT-008).

---

# General-Purpose Agents

Personal assistants and general agents. They are not coding platforms; they are recorded for the automation flows (T-122).

## OpenClaw

Repository

https://github.com/openclaw/openclaw

Notes

MIT. Personal assistant that runs on the user's computer and answers in messaging channels; models and agent harnesses (Claude, Codex, local models) are plugins. Its daily update check is on by default and derives approximate location from the request. Reference (REF-006). Researched 2026-12-04 (RPT-008).

---

## Hermes Agent

Repository

https://github.com/NousResearch/hermes-agent

Notes

MIT. Self-improving agent from Nous Research: terminal interface, messaging gateway, scheduled automations, subagents; works with any model provider. Reference (REF-007). Researched 2026-12-04 (RPT-008).

---

# Models

Free and open alternatives to paid models, in two groups: open-weight models that run locally and free API tiers. The category, fields and update process are defined by ADR-006. Hardware references: a GPU workstation and a light laptop.

## Local Inference Tools

### llmfit

https://github.com/AlexsJones/llmfit

Detects CPU, RAM and GPU and recommends which open models fit the machine (MIT). AMD GPUs are detected through `rocm-smi`; ROCm does not officially support the Polaris (RX 400/500), so a manual memory override may be needed. Intake 2026-12-01. Selective (UTL-020). Researched 2026-12-03 (RPT-007).

### colibri

https://github.com/JustVugg/colibri

C inference engine that runs large mixture-of-experts models by keeping the active part in RAM and reading experts from disk (Apache-2.0). Needs 8 GB RAM minimum (16 GB recommended) and 22 GB of disk for the smallest model; GPU optional (Vulkan or CUDA). Intake 2026-12-01. Reference (UTL-021). Researched 2026-12-03 (RPT-007).

## Open-Weight Models

### MiniMax

https://www.minimax.io/

Open-weight models for coding and agents. Licenses differ by version: M2 and M2.5 were released under MIT; M2.7 requires written authorization for commercial use. Too large to run locally on a test machine; usable through an API. Intake 2026-12-01. Reference (MDL-007). Researched 2026-12-03 (RPT-007).

## Free API Tiers

### Groq

https://groq.com/

Hosted inference with a free API tier; limits apply. Intake 2026-12-01. Adopted (MDL-004). Researched 2026-12-03 (RPT-007).

### Ollama

https://github.com/ollama/ollama

MIT. Local model runner with Vulkan support and launch commands for Claude Code, OpenCode and Codex. Adopted (UTL-018). Researched 2026-12-03 (RPT-007).

### llama.cpp

https://github.com/ggml-org/llama.cpp

MIT. Inference engine under Ollama. Reference (UTL-019). Researched 2026-12-03 (RPT-007).

### Qwen3-Coder 30B-A3B, gpt-oss-20b, Devstral Small 2

https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct, https://huggingface.co/openai/gpt-oss-20b, https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512

Apache-2.0 open-weight coding models that fit a GPU workstation. Adopted (MDL-001, MDL-002, MDL-003; Devstral with a slowness note). Researched 2026-12-03 (RPT-007).

### OpenRouter free models, Gemini API free tier

https://openrouter.ai, https://ai.google.dev

OpenRouter selective (MDL-005); Gemini adopted under the privacy rule of ADR-006 (MDL-006). Cerebras (no permanent free tier) and GitHub Models (retired) not recorded. Researched 2026-12-03 (RPT-007).

---

# Guides (content kept outside the repository)

Guides are not stored or summarized in this repository. They are listed here only as a record of the sources used; their content is kept in the project dashboard, in its setup section (T-123). Repositories they reference are extracted and added to the sections above when their phase starts.

| Guide | Location | Status |
|-------|----------|--------|
| Claude Skills Guide | https://promptible.notion.site/Claude-Skills-with-skills-sh-Install-Audit-Your-First-Skill-Safely-Complete-Beginner-Guide-d0288b32007c4990a0b5ef2844f6a8eb | Moved out of the source list on 2026-12-01 |
| Claude Power User Guide | Private Notion page (no public URL) | Moved out of the source list on 2026-12-01 |
| Claude Code Pro Setup | https://www.tododeia.com/community/setup-claude-code-pro | Moved out of the source list on 2026-12-01 |
| Google Document | https://docs.google.com/document/d/1sEqJThF-7yWQznoQLloE6sZwG3oOgeFSvKvz_QOp-nw/mobilebasic | Moved out of the source list on 2026-12-01 |
| Codex inside Claude Code | https://www.tododeia.com/community/codex-plugin-hack | Intake 2026-12-01 |
| Fable orchestrates, Codex executes | https://www.tododeia.com/community/fable-orquesta-codex | Intake 2026-12-01 |
| Claude loops guide | https://ezye.com.au/guide/claude-loops | Intake 2026-12-01; not reachable from the research environment |
| Getting started with loops (Anthropic) | https://claude.com/blog/getting-started-with-loops | Found during intake 2026-12-01 |
| Resource page (Netlify) | https://shimmering-horse-26068d.netlify.app/ | Intake 2026-12-01; not reachable from the research environment |
| Resource page (Vercel) | https://recursos-instagram.vercel.app/matt | Intake 2026-12-01; not reachable from the research environment |
| Google Drive file | https://drive.google.com/file/d/17_rafLtdEHU2a9D8QB_3XBOl9g-alkM-/view | Intake 2026-12-01; not reachable from the research environment |
| Google Drive file | https://drive.google.com/file/d/1CwpJVDAo1Qjc5tawOSRaGcSyl4GNlBBv/view | Intake 2026-12-01; not reachable from the research environment |
| Google Drive file | https://drive.google.com/file/d/1w3N6lSg_HLtxXXmFmToym5adbqRZin29/view | Intake 2026-12-01; not reachable from the research environment |
| Google Drive folder | https://drive.google.com/drive/folders/1kmmqPynbmL3b8XgHn958AvyKA11UUE3q | Intake 2026-12-01; not reachable from the research environment |
| Trifecta Perfecta | https://www.tododeia.com/community/trifecta-perfecta | Moved out of the source list on 2026-12-02 (RPT-002, Iteration 2); the tools it chains remain sources |

---

# Source Intake Register

Every link received is recorded with its outcome. Tracking parameters (`mcp_token`, `fbclid`, `utm_*`) are removed from all URLs.

## Intake 2026-12-01

Input: a list of 36 links (repositories, sites, guides and Instagram reels) and a second list of 5 reels. The reels were read through their public captions, extracted with `yt-dlp`; spoken content was not transcribed.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| Instagram reel `DezqTNntHJZ` (listed twice) | Claude Code mods | Recorded in `PLT-002` (Component Organization) |
| https://github.com/AlexsJones/llmtit | Not found; typo of `llmfit` | Duplicate of llmfit |
| https://github.com/AlexsJones/llmfit | llmfit | Added (Models) |
| Instagram reel `DgOV-ShBC6U` | Obscura | Added (MCP Servers): reference in RPT-004; resource file MCP-030 and adoption on 2026-12-07 |
| Instagram reel `DgYzYXzBLl2` and https://github.com/msitarzewski/agency-agents | Agency Agents | Already listed (Agents) |
| Instagram reel `DgIs_wbDGrS` | Shirudo (Linux eBPF security, preview) | Discarded: outside the scope of this knowledge base |
| Instagram reel `DfuvHwSieKI` | Awesome Claude Code | Merged into Awesome Claude (Additional References) |
| Instagram reel `De9eY9My9lU` | Groq, Krea AI, Suno | Groq added (Models); Krea AI and Suno discarded: not development tools |
| https://github.com/danluu/post-mortems | Post-mortems | Added (Additional References) |
| https://github.com/JustVugg/colibri | colibri | Added (Models) |
| Instagram reel `DdEmPd4CFqh` | context-mode (`mksglu/context-mode`) | Discarded: Elastic License 2.0, not open source |
| Instagram reel `DdEUuZVEY0G` | DeepSeek Harness | Added (Alternative Coding Agents) |
| Instagram reel `Ddcq4tlhKjy` | No tool named | No recoverable source |
| https://www.minimax.io/ | MiniMax | Added (Models) |
| https://prompts.chat/ | prompts.chat | Added (Additional References) |
| https://www.tododeia.com/community/codex-plugin-hack | Guide about `openai/codex-plugin-cc` | Guide listed above; the plugin added (Plugins) |
| https://www.tododeia.com/community/fable-orquesta-codex | Guide | Guide listed above |
| https://www.tododeia.com/community/setup-claude-code-pro | Claude Code Pro Setup | Already listed; moved to Guides |
| https://www.tododeia.com/community/prompt-master | Prompt Master | Already listed (Skills, `SKL-007`) |
| https://github.com/multica-ai/andrej-karpathy-skills | Andrej Karpathy Skills | Already listed (Skills, `SKL-001`) |
| Notion page "10 Fastest Growing GitHub Repositories" | Trending GitHub Resources | Already listed (Additional References) |
| Google Document `1sEqJThF…` | Google Document | Already listed; moved to Guides |
| Netlify and Vercel resource pages, three Google Drive files and one folder | Guides | Guides listed above |
| https://ezye.com.au/guide/claude-loops | Guide | Guide listed above |
| https://github.com/guillaumemeyer/watermarks-remover | Removes AI provenance marks from content | Discarded: not a development tool; risk of misuse |
| https://sonaria.pro/tokens | Unidentified | Discarded: content could not be identified |
| https://awesomeclaude.ai/ | Awesome Claude | Added (Additional References) |
| https://github.com/abi/screenshot-to-code | Screenshot to Code | Added (Engineering Resources) |
| https://chatllm.abacus.ai/ | ChatLLM (Abacus.AI) | Discarded: paid service, not open source |
| Instagram reel `De5F8nlCXSb` (second list) | Replica (`Jakeschincariol/replica-skill`) | Added (Skills) |
| Instagram reel `DfH_kqrn370` (second list) | Orca (`stablyai/orca`) | Added (Development Environments) |
| Second list: reels `DgOV-ShBC6U`, `DgIs_wbDGrS`, `Ddcq4tlhKjy` | Repeated | Same outcome as above |

### Alternatives search (requested on 2026-12-01)

Open-source alternatives to the target platforms and to Orca. Only OSI-approved licenses are accepted.

| Candidate | Outcome |
|-----------|---------|
| goose, Pi, OpenHands, Qwen Code, Mistral Vibe, Kimi CLI, Cline, Kilo Code, Aider, Roo Code | Added (Alternative Coding Agents) |
| Emdash, Xum, Claude Squad, opcode | Added (Development Environments) |
| OpenClaw, Hermes Agent | Added (General-Purpose Agents) |
| Crush (`charmbracelet/crush`) | Discarded: Functional Source License, not open source |
| Vibe Kanban (`BloopAI/vibe-kanban`) | Discarded: the project is being discontinued |
| Crystal (`stravu/crystal`) | Discarded: deprecated in February 2026 and replaced by Nimbalyst (not evaluated) |
| Continue (`continuedev/continue`) | Discarded: repository no longer maintained (read-only) |
| Plandex (`plandex-ai/plandex`) | Discarded: no activity since 2025-10-03 |

## Intake 2026-12-02 (T-120 agent sources)

Input: agent sources proposed for the extended Phase 2 research and approved on 2026-12-02. Evidence from clones on 2026-12-02 (RPT-002, Iteration 2).

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/wshobson/agents | wshobson/agents | Added (Agents) |
| https://github.com/VoltAgent/awesome-claude-code-subagents | Awesome Claude Code Subagents | Added (Agents) |
| https://github.com/0xfurai/claude-code-subagents | Claude Code Subagents (0xfurai) | Added (Agents) |
| https://github.com/davepoon/claude-code-subagents-collection | Build with Claude | Added (Agents) |
| https://github.com/darrenhinde/OpenAgentsControl | OpenAgentsControl | Added (Agents) |
| https://github.com/contains-studio/agents | Agent collection | Discarded: no license file; no commits since 2025-07-28 |
| https://github.com/iannuttall/claude-agents | Agent collection | Discarded: a single commit (2025-07-25); inactive |
| https://github.com/lst97/claude-code-sub-agents | Agent collection | Discarded: no commits since 2025-08-15 |
| https://github.com/rahulvrane/awesome-claude-agents | Link list | Discarded: no agents; no commits since 2025-08-01 |
| https://github.com/vijaythecoder/awesome-claude-agents | Agent collection | Discarded: no commits since 2025-10-29 |
| https://github.com/VoltAgent/awesome-agent-skills | Skills directory | Noted for Phase 3 (Skills); not an agent source |
| https://www.tododeia.com/community/trifecta-perfecta | Guide | Moved to Guides |

## Intake 2026-12-02 (development domains, RPT-002 Iteration 3)

Input: search for agent sources per development domain (ADR-009). Evidence from clones on 2026-12-02.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/Laith0003/ux-skill | ux-skill | Added (Skills; Phase 3) |
| https://github.com/nexu-io/open-design | Open Design | Added (Development Environments) |
| https://github.com/nyldn/claude-octopus | Claude Octopus | Added (Plugins; Phase 4) |
| https://github.com/dmdhrumilmistry/security-harness | Security Harness | Added (Engineering Resources; Phase 5) |
| https://github.com/0xSteph/pentest-ai-agents | Pentest AI Agents | Added as reference (Agents) |
| https://github.com/H-mmer/pentest-agents | Offensive security suite | Discarded: no license file |
| https://github.com/mustafakendiguzel/claude-code-ui-agents | UI prompt collection | Discarded: no commits since 2025-08-08 |

## Intake 2026-12-02 (Phase 3, skills)

Input: official skill repositories and a domain search (security, data and machine learning) for RPT-003.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/anthropics/skills | Anthropic Skills | Added (Skills) |
| https://github.com/openai/skills | OpenAI Skills | Added (Skills) |
| https://github.com/vercel-labs/agent-skills | Vercel Agent Skills | Added (Skills) |
| https://github.com/trailofbits/skills | Trail of Bits Skills | Added (Skills) |
| https://github.com/probabl-ai/skills | Probabl Skills | Added (Skills) |
| https://github.com/K-Dense-AI/scientific-agent-skills | Scientific Agent Skills (K-Dense) | Added (Skills) |
| https://github.com/Kilo-Org/skills | Kilo Skills | Added (Skills) |
| https://github.com/VoltAgent/awesome-agent-skills | Awesome Agent Skills (VoltAgent) | Added (Skills) |

## Intake 2026-12-02 (Phase 4, plugins, MCP servers and mods)

Input: mod documentation and catalogues, OpenCode plugin list, and an MCP search per development domain for RPT-004.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/anthropics/claude-code-playground | Claude Code Playground (mods) | Added (Plugins) |
| https://github.com/karanb192/awesome-claude-code-mods | Awesome Claude Code Mods (catalogue) | Added (Plugins) |
| https://github.com/whyashthakker/awesome-claude-code-mods | Awesome Claude Code Mods (starter library) | Added (Plugins) |
| https://github.com/hamzafer/claude-code-mods | Claude Code Mods (hamzafer) | Added (Plugins) |
| https://github.com/awesome-opencode/awesome-opencode | Awesome OpenCode | Added (Plugins) |
| https://github.com/kenryu42/claude-code-safety-net | CC Safety Net | Added (Plugins) |
| https://github.com/backnotprop/plannotator | Plannotator | Added (Plugins) |
| https://github.com/777genius/agent-notifications | Agent Notifications | Added (Plugins) |
| https://github.com/scasella/claude-flightdeck | Claude Flightdeck | Added (Plugins) |
| https://github.com/data-goblin/claude-code-filetree | Claude Code Filetree | Added (Plugins) |
| https://github.com/slkiser/opencode-quota | OpenCode Quota | Added (Plugins) |
| https://github.com/aihaipeng/opencode-dir-tree-tui | OpenCode Dir Tree TUI | Added (Plugins) |
| https://github.com/fatihtoprakk/opencode-light-themes | OpenCode Light Themes | Added (Plugins) |
| https://github.com/modelcontextprotocol/servers/tree/main/src/git | MCP Reference Servers (Git) | Added (MCP Servers) |
| https://github.com/ChromeDevTools/chrome-devtools-mcp | Chrome DevTools MCP | Added (MCP Servers) |
| https://github.com/googleapis/genai-toolbox | MCP Toolbox for Databases | Added (MCP Servers) |
| https://github.com/motherduckdb/mcp-server-motherduck | DuckDB / MotherDuck MCP | Added (MCP Servers) |
| https://github.com/datalayer/jupyter-mcp-server | Jupyter MCP | Added (MCP Servers) |
| https://github.com/dbt-labs/dbt-mcp | dbt MCP | Added (MCP Servers) |
| https://github.com/semgrep/semgrep/tree/develop/cli/src/semgrep/mcp | Semgrep MCP | Added (MCP Servers) |
| https://github.com/docker/mcp-gateway | Docker MCP Gateway | Added (MCP Servers) |
| https://github.com/containers/kubernetes-mcp-server | Kubernetes MCP | Added (MCP Servers) |
| https://github.com/mobile-next/mobile-mcp | Mobile MCP | Added (MCP Servers) |
| https://github.com/matcra587/claude-themes | Theme collection | Discarded: no license file |
| https://github.com/arttttt/opencode-pr-signature | OpenCode plugin | Discarded: adds AI attribution to commits and pull requests |
| https://github.com/semgrep/mcp | Semgrep MCP (standalone) | Deprecated; moved into the main `semgrep` repository |

## Intake 2026-12-03 (ADR-012, OpenCode 2)

Input: compatibility review of the adopted components on OpenCode 2 (ADR-012).

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://opencode.ai/docs/migrate-v1/ | OpenCode 2 documentation | Added (Platforms) |
| https://github.com/Gentleman-Programming/engram | Engram | Consulted: OpenCode 2 support of an installed plugin (ADR-012) |
| https://github.com/nagisanzenin/engram | Engram (learning tutor) | Consulted: different product, not a replacement (ADR-012) |
| https://github.com/fatihtoprakk/opencode-light-themes | OpenCode Light Themes | Rejected (ADR-012) |

---

## Intake 2026-12-03 (RPT-004 and RPT-003, Iteration 2)

Input: mod collections, a Threads thread on design tools, the CLI-Anything guide and four named tools proposed by the maintainer on 2026-12-03.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/nateherkai/claude-code-mods | Claude Code mods (Nate Herk) | Added (Plugins) |
| Image "8 Mods de Claude Code" | Mods from hamzafer/claude-code-mods and official samples | Added (Plugins) |
| Guide "CLI Anything" (Google Drive PDF) | CLI-Anything | Added (Plugins) |
| Ponytail, agentreach, SkillSpector, FreeLLMAPI | Named tools | Added (Plugins, Engineering Resources) |
| Threads thread, design skills | Impeccable, ibelick, Emil Kowalski, Uizze, Taste Skill, Interface Design, Hallmark, Stageshow | Added (Skills) |
| Threads thread, resources | ThinkUI, 21st.dev, Bencho (MCP Servers); shadcn/ui, Lucide (Additional References) | Added |
| https://supply.madebyoversight.com | Oversight Supply | Discarded: commercial templates |
| https://horizonx.so | HorizonX | Discarded: commercial subscription |
| https://agent.abacus.ai/gwp | Abacus AI Agent | Discarded as a mod: commercial general agent |
| https://recursos.relevx.com | RelevX resources | Discarded: registration-gated files without repository or license |
| outclass.design, getshipframe.com | Outclass, Shipframe | Not identified |
| https://github.com/aiwithremy/claude-skills-llm-council | LLM Council skill | Rejected: no license; licensed alternatives compared in RPT-003, section I2.1 |

## Intake 2026-12-06 (Phase 7, RPT-010)

Input: `recursos_organizados.md`, `fuentes_reels_info2.md` and four PDF guides (Nemotron 3 Ultra with OpenCode, Agentic OS, Claude Code advisor mode, CLI-Anything), supplied by the maintainer on 2026-12-06; decisions taken on 2026-12-06. Resource files are created when the patch is approved.

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/erkamyaman/unslop-anything | unslop-anything | Added (Skills, adopted) |
| https://github.com/heydamir/unslop | unslop | Added (Skills, adopted; CC BY 4.0) |
| https://github.com/emilkowalski/skills | break-ui, mobile-native, animate-expo | Added (Skills); the other new skills not recorded |
| https://github.com/Egonex-AI/Understand-Anything | Understand Anything (alternative to Floorplan) | Added (Skills, adopted) |
| https://github.com/haydenschmitty/floorplan | Floorplan | Added (Plugins, reference) |
| Engram | Gentleman-Programming/engram (installed, not catalogued) | Added (MCP Servers, adopted) |
| https://github.com/basicmachines-co/basic-memory | Basic Memory | Added (MCP Servers, reference) |
| https://github.com/kepano/obsidian-skills, Obsidian | Obsidian Skills; Obsidian app | Added (Skills, reference); Obsidian postponed |
| Obsidian MCP servers, HeyBrain | mcp-obsidian, obsidian-mcp-server; hosted company brain | Not recorded |
| https://github.com/vercel-labs/skills | skills CLI | Added (Utilities, selective) |
| https://github.com/usestrix/strix | Strix | Rejected (2026-12-06): out of the active ecosystem; no resource file |
| ZAP, Nuclei, Darkmoon (security alternatives) | zaproxy/zaproxy, projectdiscovery/nuclei, ASCIT31/Dark-Moon | Added (Utilities: adopted, selective, reference) |
| OSV-Scanner, pip-audit, `npm audit` (decision 7) | google/osv-scanner, pypa/pip-audit, npm | Added as proposals (Utilities); `npm audit` as a check only |
| https://github.com/code-yeongyu/oh-my-openagent | Oh My OpenAgent | Added (Plugins, reference; SUL-1.0) |
| https://github.com/google-research/harness2 | Harness² | Added (References) |
| Guide "Agentic OS" (PDF) | ECC `agentic-os` skill | Added (References) |
| Guide "Nemotron 3 Ultra" (PDF) | Nemotron 3 Ultra, NVIDIA API trial | Added (Models, selective) |
| Guide "Modo Advisor" (PDF) | Claude Code advisor tool | Recorded in RPT-012 (option C, prepared) |
| Guide "CLI Anything" (PDF) | CLI-Anything (PLG-021) | Already in the catalog |
| https://github.com/kaankiziltug/logo-design-skill | Logo Design Skill | Added (Skills, reference) |
| https://github.com/neubauerwilli/seed-skill, https://github.com/patch-gg/pixelfx | Seed Skill, pixelfx | Not recorded: out of scope |
| HELM Academy, ScaleDown | Community guides; hosted compression API | Not recorded |

Not reachable on 2026-12-06 (pending research; no negative assessment implied):

| Received | Outcome |
|----------|---------|
| Omega Agent Orchestration (murphmaxxing) | Not reachable |
| AIColega, "IA sin sobrecostes" | Not reachable |
| Biblioteca Nexum AI | Not reachable; site not identified |
| TypeSafe (`docs.typesafe.ai`) | Not reachable |
| Nico Espinola, "8 repositorios de Obsidian" | Not reachable |

Coverage closure (RPT-013, 2026-12-06), proposals pending approval:

| Received | Identified as | Outcome |
|----------|---------------|---------|
| ECC agents and skills (already catalogued source) | database-reviewer, mle-reviewer, backend-patterns, database-migrations, postgres-patterns, eval-harness | Added as proposals (Agents, Skills) |
| wshobson agents (already catalogued source) | backend-architect, security-auditor, mlops-engineer, devops-troubleshooter, flutter-expert | Added as proposals (Agents) |
| https://github.com/mlflow/mlflow | MLflow | Added as proposal (Utilities) |
| https://github.com/ryoppippi/ccusage | ccusage | Added as proposal (Utilities) |
| https://github.com/supabase-community/postgres-language-server | Postgres Language Server | Added as proposal (Language servers) |
| Antigravity CLI | Gemini CLI replacement (closed source) | Added as proposal (Platforms, reference) |
| https://github.com/EveryInc/compound-engineering-plugin | Compound Engineering | Added as proposal (Methodologies, reference) |
| BMAD Method | Phase-gated multi-agent methodology | Not recorded: too heavy for a single developer |

## Intake 2026-12-07 (Phase 8, RPT-014 subagents)

| Received | Identified as | Outcome |
|----------|---------------|---------|
| https://github.com/anthropics/claude-plugins-official (already catalogued, PLG-001) | Agents of feature-dev, pr-review-toolkit, code-simplifier, code-modernization, plugin-dev (Apache-2.0 per plugin) | Added (Subagents): SAG-006 to SAG-008, SAG-012 to SAG-017, SAG-025, SAG-026; `claude-security` agents rejected (license) |
| obra/superpowers (ECO-002) | Workflow subagent prompts | Recorded (Subagents): SAG-001 to SAG-005 |
| ECC and wshobson agents (already catalogued) | docs-lookup, build-error-resolver, commit-reviewer, fastapi-reviewer, django-reviewer; search-specialist, error-detective, threat-modeling-expert, performance-engineer, ui-visual-validator, test-automator, eval-judge, prompt-engineer, bash-pro | Added (Subagents, Agents) |
| https://github.com/lst97/claude-code-sub-agents | 37 agents, overlap with wshobson | Reference |
| https://github.com/iannuttall/claude-agents | 7 agents | Reference |
| https://github.com/vijaythecoder/awesome-claude-agents | Agent team with orchestrators | Reference |
| https://github.com/proflead/codex-agents-library | Codex TOML agents | Reference for the Codex adapter (T-135) |
| https://github.com/github/awesome-copilot | VS Code Copilot agents | Reference (not a target platform) |
| https://github.com/contains-studio/agents | Agents without a license file | Rejected |
| Cursor documentation | Redirects to docs.grok.com; product renamed Grok Build | PLT-005 renamed (ADR-021) |

# Final Instructions

Some repositories and documentation pages may reference additional projects.

These secondary resources must also be investigated when they are directly related to:

- AI Coding
- AI Engineering
- Agents
- Skills
- MCPs
- Plugins
- LSPs
- OpenCode
- Claude Code
- Codex CLI
- Gemini CLI
- Grok Build (formerly Cursor, ADR-021)

Only include secondary resources in the final recommendations if they provide significant value.

Avoid redundant tools.

Prioritize mature, actively maintained, provider-agnostic and reusable solutions.

The objective is to recommend the smallest possible set of high-quality tools that together form a complete AI development ecosystem.
