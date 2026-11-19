# AI Research Sources

> Master research dataset for evaluating AI development platforms, ecosystems, agents, skills, plugins, MCPs, LSPs, workflows and engineering methodologies.


---

Version: v1.1
Last Updated: 2026-11-18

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
- Cursor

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
  - Cursor
- Whether it is reusable across multiple platforms.
- Recommended adoption priority.

---

# Existing Environment

Avoid recommending tools that duplicate existing functionality unless they clearly provide substantial improvements.

---

# Sources

---

# Platforms

No external repositories yet.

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

# MCP Servers

Baseline: MCP servers already installed in the workstation (`research-environment.md`). Additional MCP sources are added here before Phase 4 starts.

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

Installed with an open issue (`research-environment.md`).

---

## Engran

Custom MCP (`research-environment.md`). Repository not documented.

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

---

## Ruflo

Priority: High

Repository

https://github.com/ruvnet/ruflo

---

## Trifecta Perfecta

Priority: Medium

Documentation

https://www.tododeia.com/community/trifecta-perfecta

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

# Engineering Resources

## MarkItDown

https://github.com/microsoft/markitdown

---

## OpenSpec

https://github.com/Fission-AI/OpenSpec

---

## AI Engineering Hub

https://github.com/patchy631/ai-engineering-hub

---

## GSD Core

https://github.com/open-gsd/gsd-core

---

## Scrapling

https://github.com/d4vinci/Scrapling

---

## Claude Code Security Review

https://github.com/anthropics/claude-code-security-review

---

## Spec Kit

https://github.com/github/spec-kit

---

# Documentation

## Skills.sh

https://www.skills.sh/

Research the complete documentation.

---

## Claude Skills Guide

https://promptible.notion.site/Claude-Skills-with-skills-sh-Install-Audit-Your-First-Skill-Safely-Complete-Beginner-Guide-d0288b32007c4990a0b5ef2844f6a8eb

Extract every referenced repository and compare it with the existing list.

---

## Claude Power User Guide

Private Notion page.

Research every repository referenced by this guide.

---

## Claude Code Pro Setup

https://www.tododeia.com/community/setup-claude-code-pro

Extract all referenced repositories and compare them against existing resources.

---

# OpenAI

## API Documentation

https://developers.openai.com/api/reference/overview

Research features that may improve AI coding workflows on the target platforms.

---

# Additional References

## Google Document

https://docs.google.com/document/d/1sEqJThF-7yWQznoQLloE6sZwG3oOgeFSvKvz_QOp-nw/mobilebasic

Analyze the document and extract every useful recommendation.

---

## Trending GitHub Resources

https://app.notion.com/p/10-Fastest-Growing-GitHub-Repositories-This-Week-384a0746d23780db836cfa280369e06f

Identify repositories relevant to this ecosystem.

Ignore unrelated projects.

---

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
- Cursor

Only include secondary resources in the final recommendations if they provide significant value.

Avoid redundant tools.

Prioritize mature, actively maintained, provider-agnostic and reusable solutions.

The objective is to recommend the smallest possible set of high-quality tools that together form a complete AI development ecosystem.
