# Subagents

## Resource Index

| ID | Resource | Summary |
|----|----------|---------|
| SAG-001 | [Superpowers Implementer](./SAG-001-superpowers-implementer.md) | Implements one task of a written plan test-first and reports back to the controller. |
| SAG-002 | [Superpowers Task Reviewer](./SAG-002-superpowers-task-reviewer.md) | Reviews one implemented task against its brief: specification compliance and code quality. |
| SAG-003 | [Superpowers Re-Reviewer](./SAG-003-superpowers-re-reviewer.md) | Verifies that each finding of a previous review was fixed and that the fix broke nothing. |
| SAG-004 | [Superpowers Code Reviewer](./SAG-004-superpowers-code-reviewer.md) | Reviews a finished branch or change before merge, including the final whole-branch review. |
| SAG-005 | [Superpowers Builder Check](./SAG-005-superpowers-builder-check.md) | Reads a written design as a builder would and lists the questions that still block planning. |
| SAG-006 | [Code Explorer](./SAG-006-code-explorer.md) | Traces how an existing feature works through the codebase and reports entry points, flow and dependencies. |
| SAG-007 | [Code Architect](./SAG-007-code-architect.md) | Designs a feature from the codebase's existing patterns and returns an implementation blueprint. |
| SAG-008 | [Legacy Analyst](./SAG-008-legacy-analyst.md) | Reads an unfamiliar or legacy codebase and reports structure, behavior, dependencies and dead code. |
| SAG-009 | [Docs Lookup](./SAG-009-docs-lookup.md) | Answers library and API questions with current documentation fetched through Context7. |
| SAG-010 | [Search Specialist](./SAG-010-search-specialist.md) | Runs focused web research and returns sourced findings. |
| SAG-011 | [Error Detective](./SAG-011-error-detective.md) | Searches logs and code for error patterns and returns a root-cause hypothesis with evidence. |
| SAG-012 | [Silent Failure Hunter](./SAG-012-silent-failure-hunter.md) | Finds swallowed errors, bad fallbacks and missing error propagation in a change. |
| SAG-013 | [Type Design Analyzer](./SAG-013-type-design-analyzer.md) | Rates the design of new or changed types: encapsulation, invariants and how well they are enforced. |
| SAG-014 | [PR Test Analyzer](./SAG-014-pr-test-analyzer.md) | Checks whether the tests of a change cover its critical behavior and edge cases. |
| SAG-015 | [Comment Analyzer](./SAG-015-comment-analyzer.md) | Checks code comments and docstrings for accuracy and long-term value. |
| SAG-016 | [Code Simplifier](./SAG-016-code-simplifier.md) | Simplifies recently changed code for clarity and consistency without changing behavior. |
| SAG-017 | [Architecture Critic](./SAG-017-architecture-critic.md) | Adversarial review of a proposed architecture: over-engineering, missed requirements and simpler alternatives. |
| SAG-018 | [Threat Modeling Expert](./SAG-018-threat-modeling-expert.md) | Builds a threat model of a design (STRIDE, attack trees) and extracts security requirements. |
| SAG-019 | [Performance Engineer](./SAG-019-performance-engineer.md) | Profiles application performance (response time, memory, queries) and recommends optimizations by impact. |
| SAG-020 | [UI Visual Validator](./SAG-020-ui-visual-validator.md) | Checks UI changes against the intended design from screenshots and reports visual regressions. |
| SAG-021 | [Test Automator](./SAG-021-test-automator.md) | Writes and maintains automated test suites (unit, integration, end-to-end). |
| SAG-022 | [Build Error Resolver](./SAG-022-build-error-resolver.md) | Fixes build and type errors with minimal diffs, without architectural changes. |
| SAG-023 | [Docs Drift Editor](./SAG-023-docs-drift-editor.md) | Updates Markdown pages that drifted from a code change with minimal edits, never inventing commands, URLs or versions. |
| SAG-024 | [Commit Reviewer](./SAG-024-commit-reviewer.md) | Drafts or checks a Conventional Commits message from the staged diff and the repository's history. |
| SAG-025 | [Agent Creator](./SAG-025-agent-creator.md) | Writes new agent and subagent files from a description of the role. |
| SAG-026 | [Skill Reviewer](./SAG-026-skill-reviewer.md) | Reviews a skill's description, structure and instructions and suggests improvements. |
| SAG-027 | [Eval Judge](./SAG-027-eval-judge.md) | Scores skills and agents with anchored rubrics: triggering, output quality and scope. |
| SAG-028 | [Prompt Engineer](./SAG-028-prompt-engineer.md) | Designs and improves prompts and system instructions for LLM applications and agents. |

---

Generated automatically by `scripts/update_indexes.sh`.
