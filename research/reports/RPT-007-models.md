# RPT-007 — Models

**Phase 7, Iteration 1 · AI Ecosystem Technical Research (Incremental Mode)**
**Scope:** free and open alternatives to paid models (T-121): local inference programs, open-weight models that fit a test machine, and hosted free tiers, with how each target platform connects to them. Phase 7 runs in three iterations decided by the maintainer on 2026-12-03: models (this report), alternative platforms (RPT-008) and the final consolidation (RPT-999).

**Research date:** 2026-12-03

---

## 1. Method

- Shallow clones with `scripts/intake_check.py --clone`: Ollama (`ce94980`), llama.cpp (`45b8962`), llmfit (`9eb544e`), colibri (`2a89b1d`); reading of Ollama's GPU and integration documentation.
- Model cards on Hugging Face and vendor announcements for licenses and sizes; third-party trackers, dated November 2026, for free-tier limits, which change often and must be re-checked on each provider's console.
- Hardware: a GPU workstation (about 32 GB RAM and an AMD Polaris-class GPU, RX 400/500 series, without ROCm support), a light laptop (about 12 GB RAM, integrated graphics). Nothing was installed or measured.

## 2. Local inference

| Program | License | Finding |
|---------|---------|---------|
| Ollama | MIT | ROCm support starts at newer Radeon generations; Polaris cards (RX 400/500 series) are covered by its Vulkan backend, which is on by default when installed. `ollama launch claude`, `ollama launch opencode` and `ollama launch codex` configure each agent with local models (Anthropic-compatible API for Claude Code). No Gemini CLI or Cursor integration is listed |
| llama.cpp | MIT | The engine under Ollama; Vulkan backend; `llama-server` with an OpenAI-compatible API |
| llmfit | MIT | Recommends models per machine; detects AMD GPUs through `rocm-smi`, so the memory of Polaris cards (RX 400/500 series) has to be given by hand |
| colibri | Apache-2.0 | Experimental engine for large MoE models from disk |

## 3. Open-weight models for a GPU workstation

| Model | License | Size | Finding |
|-------|---------|------|---------|
| Qwen3-Coder 30B-A3B Instruct | Apache-2.0 | 30.5B total, 3.3B active; about 19 GB at Q4_K_M | Mixture of experts: few active parameters, so it runs on a GPU workstation's CPU and RAM at a usable speed; tool calling; the card advises 32K context if memory runs out |
| gpt-oss-20b | Apache-2.0 (usage policy) | 21B total, 3.6B active; runs within 16 GB | Reasoning and tool use; also on Groq's free tier |
| Devstral Small 2 (24B) | Apache-2.0 | Dense 24B; about 14 GB at Q4_K_M | 68.0% on SWE-bench Verified according to Mistral; dense, so every token uses all parameters: slow on a GPU workstation's CPU |

A light laptop cannot hold these models; locally it can only run small completion models.

## 4. Hosted free tiers (observed November 2026)

| Provider | Finding |
|----------|---------|
| Groq | gpt-oss-120b, gpt-oss-20b and Qwen3.8 27B; 30 requests a minute, 1,000 requests and 200,000 tokens a day per model; no card; free-tier data not used for training |
| OpenRouter | Free models (`:free`): 20 requests a minute, 50 a day or 1,000 after buying 10 credits; the roster and each model's data policy change |
| Gemini API | About 1M tokens of context; limits shown per project in AI Studio; free-tier prompts may be used for training outside the EEA, Switzerland and the UK |
| Cerebras | No permanent free tier since 2026-07-16 (trial credit with a card) |
| GitHub Models | Retired on 2026-07-30 |
| MiniMax | Open-weight models too large for a test machine; licenses differ by version |

## 5. Notes for the Architecture Review

1. A models layer with dated figures and a re-check flow, since limits and catalogs change weekly.
2. Ollama with Vulkan on a GPU workstation; MoE models first.
3. Hosted tiers for a light laptop, with a privacy rule for providers that may train on prompts.

## 6. Sources Consulted

Repositories at the commits above; model cards `huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct`, `huggingface.co/openai/gpt-oss-20b`, `huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512`; `openai.com/index/introducing-gpt-oss`; `mistral.ai/news/devstral-2-vibe-cli`; free-tier trackers (OpenRouter's comparison, plugsky.com, gravity.fast, klymentiev.com, freellm.today), November 2026.
