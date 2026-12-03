# Architecture Review Report

Report ID: RPT-007

Review Type: Architecture Review

Status: Accepted

Date: 2026-12-03

Reviewer: Repository Maintainer

Related Research Report:

- RPT-007-models.md

Related ADRs:

- ADR-006 — Models Layer

---

# Objective

Decide the free and open model options of the project (T-121), Phase 7, Iteration 1.

---

# Decisions Taken by the Maintainer

| Question | Decision |
|----------|----------|
| Order | T-121 and T-124 before the final consolidation: Phase 7 runs in three iterations (2026-12-03) |
| Redundancy in the consolidation | Mark conflicts and document when to use each component; nothing is removed (2026-12-03) |
| Selection | Approved on 2026-12-03, with Devstral Small 2 and the Gemini API free tier adopted as well |

---

# Selected Resources

| Resource | Decision | Conditions and reasons |
|----------|----------|------------------------|
| UTL-018 Ollama | Adopted | Vulkan backend on a GPU workstation |
| UTL-019 llama.cpp | Reference | Used through Ollama |
| UTL-020 llmfit | Selective | GPU memory given by hand on a GPU workstation |
| UTL-021 colibri | Reference | Experimental |
| MDL-001 Qwen3-Coder 30B-A3B | Adopted | a GPU workstation, local |
| MDL-002 gpt-oss-20b | Adopted | a GPU workstation, local; hosted on Groq for a light laptop |
| MDL-003 Devstral Small 2 | Adopted | Possible slowness on a GPU workstation (dense model) |
| MDL-004 Groq free tier | Adopted | Main option for a light laptop |
| MDL-005 OpenRouter free models | Selective | Check each model's data policy |
| MDL-006 Gemini API free tier | Adopted | Privacy rule of ADR-006: never with private, client or study and partner code |
| MDL-007 MiniMax | Reference | Too large to run locally |
| Cerebras, GitHub Models | Not recorded | No permanent free tier; retired |

---

# Review Status

Iteration 1 accepted on 2026-12-03. Phase 7 continues with Iteration 2 (alternative platforms, T-124).
