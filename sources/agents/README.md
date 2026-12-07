# Agents

## Resource Index

| ID | Resource | Summary |
|----|----------|---------|
| AGT-001 | [Planner Agent](./AGT-001-planner-agent.md) | Agent responsible for structured planning of tasks, decomposition of objectives and definition of execution steps. |
| AGT-002 | [Builder Agent](./AGT-002-builder-agent.md) | Agent responsible for implementing planned tasks into executable outputs. |
| AGT-003 | [Review Agent](./AGT-003-review-agent.md) | Agent responsible for validating outputs against specifications and quality standards. |
| AGT-004 | [Ship Agent](./AGT-004-ship-agent.md) | Agent responsible for final packaging, deployment preparation and delivery of outputs. |
| AGT-005 | [Dev Code Agent](./AGT-005-dev-code.md) | Agent focused on software development assistance, refactoring and iterative code improvement. |
| AGT-006 | [Doc Master Agent](./AGT-006-doc-master.md) | Agent responsible for generating, maintaining and structuring technical documentation. |
| AGT-007 | [QA Architect Agent](./AGT-007-qa-architect.md) | Agent responsible for validation, quality assurance and architectural consistency checks. |
| AGT-008 | [Task Splitter Agent](./AGT-008-task-splitter-agent.md) | Agent responsible for decomposing complex tasks into atomic executable units. |
| AGT-009 | [Validation Agent](./AGT-009-validation-agent.md) | Agent responsible for verifying correctness, constraints, and system rules compliance. |
| AGT-010 | [Planner (ECC)](./AGT-010-planner.md) | Read-only planning agent that turns a feature request into a phased implementation plan with steps, dependencies and risks. |
| AGT-011 | [Code Reviewer (ECC)](./AGT-011-code-reviewer.md) | Code review agent that reports only findings it can prove: exact line, concrete failure mode, context read and defensible severity. |
| AGT-012 | [TDD Guide (ECC)](./AGT-012-tdd-guide.md) | Test-driven development agent that enforces red, green and refactor with a test run at each step and a coverage check. |
| AGT-013 | [Python Reviewer (ECC)](./AGT-013-python-reviewer.md) | Python review agent: diff of `.py` files, static analysis (ruff, mypy, pylint, black) and Python-specific risks by severity. |
| AGT-014 | [Security Reviewer (ECC)](./AGT-014-security-reviewer.md) | Security review agent for code that handles input, authentication, APIs or sensitive data: OWASP Top 10, secrets and unsafe patterns. |
| AGT-015 | [SQL Pro (wshobson)](./AGT-015-sql-pro.md) | SQL specialist across database engines: query optimization, schema design, performance tuning and analytical SQL. |
| AGT-016 | [Debugger (wshobson, incident-response)](./AGT-016-debugger.md) | Root cause analysis agent: hypotheses, code path tracing, git bisect, dependency analysis and structured findings. |
| AGT-017 | [UI/UX Designer (wshobson)](./AGT-017-ui-ux-designer.md) | UI/UX design agent: design systems with tokens, user research, accessibility from the start and design-to-development handoff. |
| AGT-018 | [Accessibility Expert (wshobson)](./AGT-018-accessibility-expert.md) | Accessibility agent: WCAG compliance, screen readers, keyboard navigation, color contrast and accessibility testing. |
| AGT-019 | [Frontend Developer (wshobson)](./AGT-019-frontend-developer.md) | Frontend agent for React 19 and Next.js 15: components, layouts, state management, performance and accessibility. |
| AGT-020 | [TypeScript Reviewer (ECC)](./AGT-020-typescript-reviewer.md) | JavaScript and TypeScript review agent: type safety, async correctness, Node and web security, idiomatic patterns. |
| AGT-021 | [AI Engineer (wshobson)](./AGT-021-ai-engineer.md) | AI engineering agent for applications built on language models: integration, RAG, agents, vector search, safety and evaluation. |
| AGT-022 | [RAG Pipeline Reviewer (ECC)](./AGT-022-rag-pipeline-reviewer.md) | Read-only review agent for retrieval-augmented generation: retrieval quality, chunking, embeddings, evaluation and citations. |
| AGT-023 | [ML Engineer (wshobson)](./AGT-023-ml-engineer.md) | Machine learning agent: model training, serving, feature engineering, evaluation, monitoring and MLOps. |
| AGT-024 | [Data Scientist (wshobson)](./AGT-024-data-scientist.md) | Data analysis agent: exploratory analysis, statistics, predictive modeling and rigorous validation of results. |
| AGT-025 | [Data Visualization Engineer (agency-agents)](./AGT-025-data-visualization-engineer.md) | Visualization agent: chart choice by data and question, perceptually honest encodings and colorblind-safe palettes. |
| AGT-026 | [Data Engineer (wshobson)](./AGT-026-data-engineer.md) | Data engineering agent: batch and streaming pipelines, ETL and ELT, orchestration, data modeling and data quality. |
| AGT-027 | [Deployment Engineer (wshobson)](./AGT-027-deployment-engineer.md) | DevOps agent: CI/CD pipelines, GitOps, containers, deployment strategies, security and observability. |
| AGT-028 | [Mobile Developer (wshobson)](./AGT-028-mobile-developer.md) | Mobile agent for React Native, Flutter and native integrations: architecture, offline sync, performance and app store delivery. |
| AGT-029 | [Docs Architect (wshobson)](./AGT-029-docs-architect.md) | Creates long-form technical documentation from an existing codebase: architecture, design patterns and implementation details. |
| AGT-030 | [Mermaid Expert (wshobson)](./AGT-030-mermaid-expert.md) | Creates Mermaid diagrams: flowcharts, sequence diagrams, entity-relationship diagrams and architecture views. |
| AGT-031 | [Doc Updater (ECC)](./AGT-031-doc-updater.md) | Documentation and codemap specialist that updates READMEs, guides and `docs/CODEMAPS/`. |
| AGT-032 | [API Documenter (wshobson)](./AGT-032-api-documenter.md) | Writes API documentation and OpenAPI specifications. |
| AGT-033 | [Tutorial Engineer (wshobson)](./AGT-033-tutorial-engineer.md) | Writes step-by-step tutorials and learning material from code. |
| AGT-034 | [Backend Architect (wshobson)](./AGT-034-backend-architect.md) | Designs APIs and backend services for Python and Node.js projects. |
| AGT-035 | [Database Reviewer (ECC)](./AGT-035-database-reviewer.md) | Reviews PostgreSQL schemas, queries and migrations. |
| AGT-036 | [Security Auditor (wshobson)](./AGT-036-security-auditor.md) | Audits systems for security: DevSecOps, threat modeling, authentication and compliance. |
| AGT-037 | [MLE Reviewer (ECC)](./AGT-037-mle-reviewer.md) | Reviews machine-learning changes: data contracts, reproducibility, evaluation, serving and rollback. |
| AGT-038 | [MLOps Engineer (wshobson)](./AGT-038-mlops-engineer.md) | Builds ML pipelines with experiment tracking and model registries (MLflow). |
| AGT-039 | [DevOps Troubleshooter (wshobson)](./AGT-039-devops-troubleshooter.md) | Diagnoses failing builds, containers, CI pipelines and services from logs. |
| AGT-040 | [Flutter Expert (wshobson)](./AGT-040-flutter-expert.md) | Flutter and Dart development: widgets, state management, testing. |
| AGT-041 | [FastAPI Reviewer (ECC)](./AGT-041-fastapi-reviewer.md) | Reviews FastAPI code: routing, dependencies, validation, async use and tests. |
| AGT-042 | [Django Reviewer (ECC)](./AGT-042-django-reviewer.md) | Reviews Django code: models, ORM queries, views, security settings and tests. |
| AGT-043 | [Bash Pro (wshobson)](./AGT-043-bash-pro.md) | Writes and reviews defensive Bash scripts: strict mode, quoting, ShellCheck and tests. |

---

Generated automatically by `scripts/update_indexes.sh`.
