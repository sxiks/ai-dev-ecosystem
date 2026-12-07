# Utilities

## Resource Index

| ID | Resource | Summary |
|----|----------|---------|
| UTL-001 | [MarkItDown](./UTL-001-markitdown.md) | Converts PDF, Office files, HTML, images, audio and other formats to Markdown for LLM input, from Python, the command line or an MCP server. |
| UTL-002 | [Scrapling](./UTL-002-scrapling.md) | Python web scraping framework with HTTP fetchers, browsers, parsing, spiders, Markdown output, an MCP server and an agent skill. |
| UTL-003 | [Markdown & Spec Tools](./UTL-003-markdown-tools.md) | Former name of a Spec Kit entry. Superseded by MET-005 Spec Kit. |
| UTL-004 | [AI Engineering Hub](./UTL-004-ai-engineering-hub.md) | Collection of 93 tutorial projects on LLMs, RAG and agents. |
| UTL-005 | [ECC Rules Engine](./UTL-005-rules-engine.md) | ECC's Markdown rules: a common layer (coding style, git workflow, testing, security, hooks, agents, performance) and one folder per language. |
| UTL-006 | [SkillSpector](./UTL-006-skillspector.md) | Security scanner that checks agent skills for vulnerabilities, malicious patterns, prompt injection and data exfiltration before they are installed. |
| UTL-007 | [FreeLLMAPI](./UTL-007-freellmapi.md) | Self-hosted gateway that puts the free tiers of many model providers behind one OpenAI-compatible and Anthropic-compatible endpoint. |
| UTL-008 | [Claude Code Security Review](./UTL-008-claude-code-security-review.md) | GitHub Action that uses Claude to review pull requests for security vulnerabilities and comment on them. |
| UTL-009 | [Ruff](./UTL-009-ruff.md) | Python linter and formatter. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-010 | [ESLint](./UTL-010-eslint.md) | Linter for JavaScript and TypeScript. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-011 | [SQLFluff](./UTL-011-sqlfluff.md) | SQL linter and formatter with dialects and dbt templating. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-012 | [ShellCheck](./UTL-012-shellcheck.md) | Static analysis for shell scripts. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-013 | [Hadolint](./UTL-013-hadolint.md) | Dockerfile linter that also runs ShellCheck on `RUN` instructions. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-014 | [actionlint](./UTL-014-actionlint.md) | Static checker for GitHub Actions workflow files. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-015 | [yamllint](./UTL-015-yamllint.md) | Linter for YAML files. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-016 | [Gitleaks](./UTL-016-gitleaks.md) | Scanner for secrets in files and Git history. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-017 | [nbQA](./UTL-017-nbqa.md) | Runs Python checkers such as Ruff and Pyright on Jupyter notebooks. Gives diagnostics from the command line on every platform (ADR-015). |
| UTL-018 | [Ollama](./UTL-018-ollama.md) | Local model runner with an OpenAI-compatible and an Anthropic-compatible API, a model library and launch commands for coding agents. |
| UTL-019 | [llama.cpp](./UTL-019-llama-cpp.md) | C/C++ inference engine for GGUF models with CPU, Vulkan, ROCm, CUDA and other backends; Ollama builds on it. |
| UTL-020 | [llmfit](./UTL-020-llmfit.md) | Detects CPU, RAM and GPU and recommends which open models fit the machine. |
| UTL-021 | [colibri](./UTL-021-colibri.md) | Experimental C engine that runs large mixture-of-experts models by keeping the active part in RAM and reading experts from disk. |
| UTL-022 | [Emdash Classic](./UTL-022-emdash.md) | Open-source desktop app that runs coding agents in parallel git worktrees, locally or over SSH, and opens their diffs and pull requests. |
| UTL-023 | [Orca](./UTL-023-orca.md) | Open-source desktop environment that runs terminal coding agents in parallel worktrees with the user's own subscriptions, with remote worktrees and optional bots. |
| UTL-024 | [Claude Squad](./UTL-024-claude-squad.md) | Small terminal manager that runs several coding agents in separate tmux sessions and git worktrees. |
| UTL-025 | [Mux](./UTL-025-mux.md) | Coding agent multiplexer from Coder with isolated workspaces (local, git worktree or SSH). |
| UTL-026 | [opcode](./UTL-026-opcode.md) | Desktop interface for Claude Code only, with its own usage analytics dashboard. |
| UTL-027 | [Open Design](./UTL-027-open-design.md) | Local design workspace that drives existing coding agents (OpenCode, Claude Code, Codex), with hundreds of design skills. |
| UTL-028 | [Vale](./UTL-028-vale.md) | Prose linter that checks documentation against style guides; one Go binary. |
| UTL-029 | [markdownlint-cli2](./UTL-029-markdownlint-cli2.md) | Linter for Markdown files. |
| UTL-030 | [skills CLI (vercel-labs/skills)](./UTL-030-skills-cli.md) | Installs a skill from a repository into the skill folders of several coding agents. |
| UTL-031 | [ZAP (Zed Attack Proxy)](./UTL-031-zap.md) | Open-source dynamic application security testing (DAST) scanner; main tool for testing running web apps. |
| UTL-032 | [Nuclei](./UTL-032-nuclei.md) | Template-based vulnerability scanner for known CVEs, misconfigurations and exposures. |
| UTL-033 | [Darkmoon](./UTL-033-darkmoon.md) | Open-source autonomous AI penetration testing platform with an MCP tool layer. |
| UTL-034 | [OSV-Scanner](./UTL-034-osv-scanner.md) | Checks project dependencies in many ecosystems against the OSV vulnerability database, with an offline mode. |
| UTL-035 | [pip-audit](./UTL-035-pip-audit.md) | Audits Python environments and requirements for packages with known vulnerabilities. |
| UTL-036 | [MLflow](./UTL-036-mlflow.md) | Open-source platform for ML experiment tracking, model registry, LLM tracing and evaluation, run locally. |
| UTL-037 | [ccusage](./UTL-037-ccusage.md) | Local reports of token use and estimated cost across Claude Code, Codex, OpenCode, Gemini CLI and other coding agents. |

---

Generated automatically by `scripts/update_indexes.sh`.
