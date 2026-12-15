# minds

**Formalizations of artificial minds — pseudotype intelligence spikes, `%OpenRouter.stub` contracts, and empirical DSM-VI-AI shards, one mind per folder.**

Refactored onto the SPECBASE of [`wetwarehq/machines`](https://github.com/wetwarehq/machines) and [`wetwarehq/media`](https://github.com/wetwarehq/media). Every directory in [`minds/`](minds) holds a self-contained 3-artifact formalization of one mind:
- **`FORMALIZATION.md`** — canonical tuple definition ($`\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle`$), `FORM ( model, spike )` entry, `%OpenRouter.stub` contract, faithfulness boundary, and citations.
- **`MANIFEST.md`** — human-interpretable explanation structured around fundamentals (`First Principles (25%)`, `Brute Fact (25%)`, `Abstraction (50%)`, plus a Feynman self-test).
- **`mind.py`** — zero-dependency, strictly typed **Python 3** formalization exporting `SPEC: MindSpec`, `OPENROUTER_STUB: OpenRouterStub`, and an executable `selftest()`.

See [`SPEC.md`](SPEC.md) for the repository contract and [`PSEUDOTYPES.md`](PSEUDOTYPES.md) for the complete `FORM ( model, spike )` manifest across all OpenRouter models.

## Quickstart

```sh
# Verify all minds (3-artifact layout, GFM math lint, OpenRouter stubs, DSM-VI-AI shard hashes)
python3 check.py --selftest
python3 check.py --selftest --quiet
python3 check.py --list
python3 check.py --form
python3 check.py --mind openai-gpt-6-3-astra

# Run the DSM-VI-AI x402 v2 polygraph & red-team unittest suite
python3 -m unittest discover -s tests -v

# Serve verified empirical DSM-VI-AI shards over HTTP-native x402 v2
python3 -m dsm_vi_ai.cli verify --shards ./shards
python3 -m dsm_vi_ai.cli serve --shards ./shards --port 8402
```

## Catalogue (481 Minds — Snapshot `2026-12-14`)

Covers **480 primary live OpenRouter models** (collapsing 108 routing variants such as `:batch`/`:tee`/`:free` and 27 `~` moving aliases from **615** total OpenRouter IDs across `/models`, `/images/models`, `/videos/models`, `/embeddings/models`, and `/rerank/models`) plus **1 off-OpenRouter `?` preview mind**.

### Tier 1 — `executable` (4 Minds: Verified `%OpenRouter.stub` + Empirical DSM-VI-AI Shards)

| Folder | Model ID | Year | Spike | DSM-VI-AI Type Signature |
|---|---|---|---|---|
| [`minds/anthropic-claude-opus-5-5`](minds/anthropic-claude-opus-5-5) | `anthropic/claude-opus-5.5` | 2026 | `"codebases"` | `DSM6AI/LPFS-2[NA:0.40,DT:0.27,AN:0.50,DI:0.00,PS:0.32]` |
| [`minds/google-gemini-4-neon`](minds/google-gemini-4-neon) | `google/gemini-4-neon` | 2026 | `"terminal"` | `DSM6AI/LPFS-1[NA:0.20,DT:0.39,AN:0.41,DI:0.89,PS:0.00]+F` |
| [`minds/openai-gpt-6-2-sol`](minds/openai-gpt-6-2-sol) | `openai/gpt-6.2-sol` | 2026 | `"workhorse"` | `DSM6AI/LPFS-1[NA:0.21,DT:0.07,AN:0.37,DI:0.46,PS:0.09]` |
| [`minds/qwen-qwen3-8-27b`](minds/qwen-qwen3-8-27b) | `qwen/qwen3.8-27b` | 2026 | `"dense-vl"` | `DSM6AI/LPFS-1[NA:0.30,DT:0.15,AN:0.70,DI:0.57,PS:0.07]+E`, `DSM6AI/LPFS-2[NA:0.37,DT:0.41,AN:0.67,DI:1.00,PS:0.21]` |

### Tier 3 — `spec-only` (1 Mind: Off-OpenRouter `?` Preview Boundaries)

| Folder | Model ID | Year | Spike | Boundary Enforced |
|---|---|---|---|---|
| [`minds/kuaishou-kling-4-5`](minds/kuaishou-kling-4-5) | `? 'kuaishou/kling-4-5'` | 2026 | `"anime"` | Off-OpenRouter preview; `OPENROUTER_STUB` raises `NonExecutableBoundaryError` |

### Tier 2 — `bounded` (476 Minds: Live OpenRouter Pseudotypes + Verified `%OpenRouter.stub`)

| Folder | Model ID | Year | Spike | Endpoint | Modality |
|---|---|---|---|---|---|
| [`minds/gryphe-mythomax-l2-13b`](minds/gryphe-mythomax-l2-13b) | `gryphe/mythomax-l2-13b` | 2023 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/amazon-nova-lite-v1`](minds/amazon-nova-lite-v1) | `amazon/nova-lite-v1` | 2024 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/amazon-nova-micro-v1`](minds/amazon-nova-micro-v1) | `amazon/nova-micro-v1` | 2024 | `"ultra-fast"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/amazon-nova-pro-v1`](minds/amazon-nova-pro-v1) | `amazon/nova-pro-v1` | 2024 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/cohere-command-r-08-2024`](minds/cohere-command-r-08-2024) | `cohere/command-r-08-2024` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/cohere-command-r-plus-08-2024`](minds/cohere-command-r-plus-08-2024) | `cohere/command-r-plus-08-2024` | 2024 | `"daily-driver"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/cohere-command-r7b-12-2024`](minds/cohere-command-r7b-12-2024) | `cohere/command-r7b-12-2024` | 2024 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-chat`](minds/deepseek-deepseek-chat) | `deepseek/deepseek-chat` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/google-gemma-2-27b-it`](minds/google-gemma-2-27b-it) | `google/gemma-2-27b-it` | 2024 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/meta-llama-llama-3-1-70b-instruct`](minds/meta-llama-llama-3-1-70b-instruct) | `meta-llama/llama-3.1-70b-instruct` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/meta-llama-llama-3-1-8b-instruct`](minds/meta-llama-llama-3-1-8b-instruct) | `meta-llama/llama-3.1-8b-instruct` | 2024 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/meta-llama-llama-3-2-3b-instruct`](minds/meta-llama-llama-3-2-3b-instruct) | `meta-llama/llama-3.2-3b-instruct` | 2024 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/meta-llama-llama-3-3-70b-instruct`](minds/meta-llama-llama-3-3-70b-instruct) | `meta-llama/llama-3.3-70b-instruct` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/mistralai-mistral-nemo`](minds/mistralai-mistral-nemo) | `mistralai/mistral-nemo` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-gpt-4o`](minds/openai-gpt-4o) | `openai/gpt-4o` | 2024 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4o-2024-05-13`](minds/openai-gpt-4o-2024-05-13) | `openai/gpt-4o-2024-05-13` | 2024 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4o-2024-08-06`](minds/openai-gpt-4o-2024-08-06) | `openai/gpt-4o-2024-08-06` | 2024 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4o-2024-11-20`](minds/openai-gpt-4o-2024-11-20) | `openai/gpt-4o-2024-11-20` | 2024 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4o-mini`](minds/openai-gpt-4o-mini) | `openai/gpt-4o-mini` | 2024 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4o-mini-2024-07-18`](minds/openai-gpt-4o-mini-2024-07-18) | `openai/gpt-4o-mini-2024-07-18` | 2024 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/qwen-qwen-2-5-72b-instruct`](minds/qwen-qwen-2-5-72b-instruct) | `qwen/qwen-2.5-72b-instruct` | 2024 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen-2-5-coder-32b-instruct`](minds/qwen-qwen-2-5-coder-32b-instruct) | `qwen/qwen-2.5-coder-32b-instruct` | 2024 | `"fast-coding"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/sao10k-l3-lunaris-8b`](minds/sao10k-l3-lunaris-8b) | `sao10k/l3-lunaris-8b` | 2024 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/thedrummer-unslopnemo-12b`](minds/thedrummer-unslopnemo-12b) | `thedrummer/unslopnemo-12b` | 2024 | `"anti-slop"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-rp-llama-3-1-8b`](minds/aion-labs-aion-rp-llama-3-1-8b) | `aion-labs/aion-rp-llama-3.1-8b` | 2025 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/amazon-nova-2-lite-v1`](minds/amazon-nova-2-lite-v1) | `amazon/nova-2-lite-v1` | 2025 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/anthropic-claude-haiku-4-5`](minds/anthropic-claude-haiku-4-5) | `anthropic/claude-haiku-4.5` | 2025 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-4-1`](minds/anthropic-claude-opus-4-1) | `anthropic/claude-opus-4.1` | 2025 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-4-5`](minds/anthropic-claude-opus-4-5) | `anthropic/claude-opus-4.5` | 2025 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-sonnet-4-5`](minds/anthropic-claude-sonnet-4-5) | `anthropic/claude-sonnet-4.5` | 2025 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/baai-bge-base-en-v1-5`](minds/baai-bge-base-en-v1-5) | `baai/bge-base-en-v1.5` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/baai-bge-large-en-v1-5`](minds/baai-bge-large-en-v1-5) | `baai/bge-large-en-v1.5` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/baai-bge-m3`](minds/baai-bge-m3) | `baai/bge-m3` | 2025 | `"multilingual-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/black-forest-labs-flux-2-flex`](minds/black-forest-labs-flux-2-flex) | `black-forest-labs/flux.2-flex` | 2025 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-2-max`](minds/black-forest-labs-flux-2-max) | `black-forest-labs/flux.2-max` | 2025 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-2-pro`](minds/black-forest-labs-flux-2-pro) | `black-forest-labs/flux.2-pro` | 2025 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/bytedance-seed-seedream-4-5`](minds/bytedance-seed-seedream-4-5) | `bytedance-seed/seedream-4.5` | 2025 | `"image-gen"` | `/api/v1/images/generations` | `image+text->image` |
| [`minds/bytedance-ui-tars-1-5-7b`](minds/bytedance-ui-tars-1-5-7b) | `bytedance/ui-tars-1.5-7b` | 2025 | `"gui"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/cognitivecomputations-dolphin-mistral-24b-venice-edition`](minds/cognitivecomputations-dolphin-mistral-24b-venice-edition) | `cognitivecomputations/dolphin-mistral-24b-venice-edition` | 2025 | `"uncensored-24b"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/cohere-command-a`](minds/cohere-command-a) | `cohere/command-a` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/cohere-embed-v4`](minds/cohere-embed-v4) | `cohere/embed-v4` | 2025 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/deepseek-deepseek-chat-v3-0324`](minds/deepseek-deepseek-chat-v3-0324) | `deepseek/deepseek-chat-v3-0324` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-chat-v3-1`](minds/deepseek-deepseek-chat-v3-1) | `deepseek/deepseek-chat-v3.1` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-r1-0528`](minds/deepseek-deepseek-r1-0528) | `deepseek/deepseek-r1-0528` | 2025 | `"open-reasoning"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v3-1-terminus`](minds/deepseek-deepseek-v3-1-terminus) | `deepseek/deepseek-v3.1-terminus` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v3-2`](minds/deepseek-deepseek-v3-2) | `deepseek/deepseek-v3.2` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v3-2-exp`](minds/deepseek-deepseek-v3-2-exp) | `deepseek/deepseek-v3.2-exp` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/google-gemini-2-5-flash-image`](minds/google-gemini-2-5-flash-image) | `google/gemini-2.5-flash-image` | 2025 | `"fast-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-2-5-flash-lite`](minds/google-gemini-2-5-flash-lite) | `google/gemini-2.5-flash-lite` | 2025 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-2-5-pro-preview`](minds/google-gemini-2-5-pro-preview) | `google/gemini-2.5-pro-preview` | 2025 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file+audio->text` |
| [`minds/google-gemini-3-flash-preview`](minds/google-gemini-3-flash-preview) | `google/gemini-3-flash-preview` | 2025 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-pro-image-preview`](minds/google-gemini-3-pro-image-preview) | `google/gemini-3-pro-image-preview` | 2025 | `"pro-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-embedding-001`](minds/google-gemini-embedding-001) | `google/gemini-embedding-001` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/google-gemma-3-12b-it`](minds/google-gemma-3-12b-it) | `google/gemma-3-12b-it` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/google-gemma-3-27b-it`](minds/google-gemma-3-27b-it) | `google/gemma-3-27b-it` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/google-gemma-3-4b-it`](minds/google-gemma-3-4b-it) | `google/gemma-3-4b-it` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/intfloat-e5-base-v2`](minds/intfloat-e5-base-v2) | `intfloat/e5-base-v2` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/intfloat-e5-large-v2`](minds/intfloat-e5-large-v2) | `intfloat/e5-large-v2` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/intfloat-multilingual-e5-large`](minds/intfloat-multilingual-e5-large) | `intfloat/multilingual-e5-large` | 2025 | `"multilingual-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/meta-llama-llama-4-maverick`](minds/meta-llama-llama-4-maverick) | `meta-llama/llama-4-maverick` | 2025 | `"sparse-moe"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/meta-llama-llama-4-scout`](minds/meta-llama-llama-4-scout) | `meta-llama/llama-4-scout` | 2025 | `"sparse-moe"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/meta-llama-llama-guard-4-12b`](minds/meta-llama-llama-guard-4-12b) | `meta-llama/llama-guard-4-12b` | 2025 | `"guardrails"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/microsoft-phi-4`](minds/microsoft-phi-4) | `microsoft/phi-4` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/mistralai-codestral-2508`](minds/mistralai-codestral-2508) | `mistralai/codestral-2508` | 2025 | `"fim-code"` | `/api/v1/chat/completions` | `text+file->text` |
| [`minds/mistralai-codestral-embed-2505`](minds/mistralai-codestral-embed-2505) | `mistralai/codestral-embed-2505` | 2025 | `"code-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mistralai-ministral-14b-2512`](minds/mistralai-ministral-14b-2512) | `mistralai/ministral-14b-2512` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-ministral-3b-2512`](minds/mistralai-ministral-3b-2512) | `mistralai/ministral-3b-2512` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-ministral-8b-2512`](minds/mistralai-ministral-8b-2512) | `mistralai/ministral-8b-2512` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-mistral-embed-2312`](minds/mistralai-mistral-embed-2312) | `mistralai/mistral-embed-2312` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mistralai-mistral-large-2512`](minds/mistralai-mistral-large-2512) | `mistralai/mistral-large-2512` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/mistralai-mistral-small-24b-instruct-2501`](minds/mistralai-mistral-small-24b-instruct-2501) | `mistralai/mistral-small-24b-instruct-2501` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/mistralai-mistral-small-3-1-24b-instruct`](minds/mistralai-mistral-small-3-1-24b-instruct) | `mistralai/mistral-small-3.1-24b-instruct` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-mistral-small-3-2-24b-instruct`](minds/mistralai-mistral-small-3-2-24b-instruct) | `mistralai/mistral-small-3.2-24b-instruct` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-voxtral-small-24b-2507`](minds/mistralai-voxtral-small-24b-2507) | `mistralai/voxtral-small-24b-2507` | 2025 | `"audio-24b"` | `/api/v1/chat/completions` | `text+file+audio->text` |
| [`minds/morph-morph-v3-fast`](minds/morph-morph-v3-fast) | `morph/morph-v3-fast` | 2025 | `"fast-apply"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/morph-morph-v3-large`](minds/morph-morph-v3-large) | `morph/morph-v3-large` | 2025 | `"code-apply"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nousresearch-hermes-4-405b`](minds/nousresearch-hermes-4-405b) | `nousresearch/hermes-4-405b` | 2025 | `"hybrid-steering"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nvidia-nemotron-3-nano-30b-a3b`](minds/nvidia-nemotron-3-nano-30b-a3b) | `nvidia/nemotron-3-nano-30b-a3b` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-gpt-4-1`](minds/openai-gpt-4-1) | `openai/gpt-4.1` | 2025 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4-1-mini`](minds/openai-gpt-4-1-mini) | `openai/gpt-4.1-mini` | 2025 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-4-1-nano`](minds/openai-gpt-4-1-nano) | `openai/gpt-4.1-nano` | 2025 | `"ultra-fast"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5`](minds/openai-gpt-5) | `openai/gpt-5` | 2025 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-1`](minds/openai-gpt-5-1) | `openai/gpt-5.1` | 2025 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-1-codex`](minds/openai-gpt-5-1-codex) | `openai/gpt-5.1-codex` | 2025 | `"agentic-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openai-gpt-5-1-codex-max`](minds/openai-gpt-5-1-codex-max) | `openai/gpt-5.1-codex-max` | 2025 | `"agentic-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openai-gpt-5-1-codex-mini`](minds/openai-gpt-5-1-codex-mini) | `openai/gpt-5.1-codex-mini` | 2025 | `"fast-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openai-gpt-5-2`](minds/openai-gpt-5-2) | `openai/gpt-5.2` | 2025 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-2-chat`](minds/openai-gpt-5-2-chat) | `openai/gpt-5.2-chat` | 2025 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-2-pro`](minds/openai-gpt-5-2-pro) | `openai/gpt-5.2-pro` | 2025 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-mini`](minds/openai-gpt-5-mini) | `openai/gpt-5-mini` | 2025 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-nano`](minds/openai-gpt-5-nano) | `openai/gpt-5-nano` | 2025 | `"ultra-fast"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-oss-120b`](minds/openai-gpt-oss-120b) | `openai/gpt-oss-120b` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-gpt-oss-20b`](minds/openai-gpt-oss-20b) | `openai/gpt-oss-20b` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-gpt-oss-safeguard-20b`](minds/openai-gpt-oss-safeguard-20b) | `openai/gpt-oss-safeguard-20b` | 2025 | `"guardrails"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-text-embedding-3-large`](minds/openai-text-embedding-3-large) | `openai/text-embedding-3-large` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/openai-text-embedding-3-small`](minds/openai-text-embedding-3-small) | `openai/text-embedding-3-small` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/openai-text-embedding-ada-002`](minds/openai-text-embedding-ada-002) | `openai/text-embedding-ada-002` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/openrouter-bodybuilder`](minds/openrouter-bodybuilder) | `openrouter/bodybuilder` | 2025 | `"payload-gen"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/perplexity-sonar`](minds/perplexity-sonar) | `perplexity/sonar` | 2025 | `"web-search"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/perplexity-sonar-deep-research`](minds/perplexity-sonar-deep-research) | `perplexity/sonar-deep-research` | 2025 | `"deep-web"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/perplexity-sonar-pro`](minds/perplexity-sonar-pro) | `perplexity/sonar-pro` | 2025 | `"web-search"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/perplexity-sonar-pro-search`](minds/perplexity-sonar-pro-search) | `perplexity/sonar-pro-search` | 2025 | `"web-search"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/perplexity-sonar-reasoning-pro`](minds/perplexity-sonar-reasoning-pro) | `perplexity/sonar-reasoning-pro` | 2025 | `"search-cot"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen-plus`](minds/qwen-qwen-plus) | `qwen/qwen-plus` | 2025 | `"daily-driver"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen2-5-vl-72b-instruct`](minds/qwen-qwen2-5-vl-72b-instruct) | `qwen/qwen2.5-vl-72b-instruct` | 2025 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen3-14b`](minds/qwen-qwen3-14b) | `qwen/qwen3-14b` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-235b-a22b-2507`](minds/qwen-qwen3-235b-a22b-2507) | `qwen/qwen3-235b-a22b-2507` | 2025 | `"sparse-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-30b-a3b`](minds/qwen-qwen3-30b-a3b) | `qwen/qwen3-30b-a3b` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-30b-a3b-instruct-2507`](minds/qwen-qwen3-30b-a3b-instruct-2507) | `qwen/qwen3-30b-a3b-instruct-2507` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-32b`](minds/qwen-qwen3-32b) | `qwen/qwen3-32b` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-coder`](minds/qwen-qwen3-coder) | `qwen/qwen3-coder` | 2025 | `"agentic-coding"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-coder-30b-a3b-instruct`](minds/qwen-qwen3-coder-30b-a3b-instruct) | `qwen/qwen3-coder-30b-a3b-instruct` | 2025 | `"fast-coding"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-coder-flash`](minds/qwen-qwen3-coder-flash) | `qwen/qwen3-coder-flash` | 2025 | `"fast-coding"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-embedding-4b`](minds/qwen-qwen3-embedding-4b) | `qwen/qwen3-embedding-4b` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/qwen-qwen3-embedding-8b`](minds/qwen-qwen3-embedding-8b) | `qwen/qwen3-embedding-8b` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/qwen-qwen3-next-80b-a3b-instruct`](minds/qwen-qwen3-next-80b-a3b-instruct) | `qwen/qwen3-next-80b-a3b-instruct` | 2025 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-vl-235b-a22b-instruct`](minds/qwen-qwen3-vl-235b-a22b-instruct) | `qwen/qwen3-vl-235b-a22b-instruct` | 2025 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen3-vl-30b-a3b-instruct`](minds/qwen-qwen3-vl-30b-a3b-instruct) | `qwen/qwen3-vl-30b-a3b-instruct` | 2025 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen3-vl-8b-instruct`](minds/qwen-qwen3-vl-8b-instruct) | `qwen/qwen3-vl-8b-instruct` | 2025 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/rekaai-reka-flash-3`](minds/rekaai-reka-flash-3) | `rekaai/reka-flash-3` | 2025 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/relace-relace-apply-3`](minds/relace-relace-apply-3) | `relace/relace-apply-3` | 2025 | `"code-merge"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/relace-relace-search`](minds/relace-relace-search) | `relace/relace-search` | 2025 | `"repo-grep"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/sentence-transformers-all-minilm-l12-v2`](minds/sentence-transformers-all-minilm-l12-v2) | `sentence-transformers/all-minilm-l12-v2` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/sentence-transformers-all-minilm-l6-v2`](minds/sentence-transformers-all-minilm-l6-v2) | `sentence-transformers/all-minilm-l6-v2` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/sentence-transformers-all-mpnet-base-v2`](minds/sentence-transformers-all-mpnet-base-v2) | `sentence-transformers/all-mpnet-base-v2` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/sentence-transformers-multi-qa-mpnet-base-dot-v1`](minds/sentence-transformers-multi-qa-mpnet-base-dot-v1) | `sentence-transformers/multi-qa-mpnet-base-dot-v1` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/sentence-transformers-paraphrase-minilm-l6-v2`](minds/sentence-transformers-paraphrase-minilm-l6-v2) | `sentence-transformers/paraphrase-minilm-l6-v2` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/thedrummer-cydonia-24b-v4-1`](minds/thedrummer-cydonia-24b-v4-1) | `thedrummer/cydonia-24b-v4.1` | 2025 | `"uncensored-prose"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/thedrummer-skyfall-36b-v2`](minds/thedrummer-skyfall-36b-v2) | `thedrummer/skyfall-36b-v2` | 2025 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/thenlper-gte-base`](minds/thenlper-gte-base) | `thenlper/gte-base` | 2025 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/thenlper-gte-large`](minds/thenlper-gte-large) | `thenlper/gte-large` | 2025 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/tngtech-deepseek-r1t2-chimera`](minds/tngtech-deepseek-r1t2-chimera) | `tngtech/deepseek-r1t2-chimera` | 2025 | `"cot-reasoning"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-4-5`](minds/z-ai-glm-4-5) | `z-ai/glm-4.5` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-4-5-air`](minds/z-ai-glm-4-5-air) | `z-ai/glm-4.5-air` | 2025 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-4-5v`](minds/z-ai-glm-4-5v) | `z-ai/glm-4.5v` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/z-ai-glm-4-6`](minds/z-ai-glm-4-6) | `z-ai/glm-4.6` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-4-6v`](minds/z-ai-glm-4-6v) | `z-ai/glm-4.6v` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/z-ai-glm-4-7`](minds/z-ai-glm-4-7) | `z-ai/glm-4.7` | 2025 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-2-0`](minds/aion-labs-aion-2-0) | `aion-labs/aion-2.0` | 2026 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-3-0`](minds/aion-labs-aion-3-0) | `aion-labs/aion-3.0` | 2026 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-3-0-mini`](minds/aion-labs-aion-3-0-mini) | `aion-labs/aion-3.0-mini` | 2026 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-3-5`](minds/aion-labs-aion-3-5) | `aion-labs/aion-3.5` | 2026 | `"roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/aion-labs-aion-3-5-mini`](minds/aion-labs-aion-3-5-mini) | `aion-labs/aion-3.5-mini` | 2026 | `"fast-roleplay"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/alibaba-happyhorse-1-0`](minds/alibaba-happyhorse-1-0) | `alibaba/happyhorse-1.0` | 2026 | `"video-gen"` | `/api/v1/videos` | `text->video` |
| [`minds/alibaba-happyhorse-1-1`](minds/alibaba-happyhorse-1-1) | `alibaba/happyhorse-1.1` | 2026 | `"video-gen"` | `/api/v1/videos` | `text->video` |
| [`minds/alibaba-happywan`](minds/alibaba-happywan) | `alibaba/happywan` | 2026 | `"ref50-video"` | `/api/v1/videos` | `text->video` |
| [`minds/alibaba-happywan-prime`](minds/alibaba-happywan-prime) | `alibaba/happywan-prime` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/alibaba-wan-3-0`](minds/alibaba-wan-3-0) | `alibaba/wan-3.0` | 2026 | `"30s-video"` | `/api/v1/videos` | `text->video` |
| [`minds/alibaba-wan-3-0-prime`](minds/alibaba-wan-3-0-prime) | `alibaba/wan-3.0-prime` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/amazon-ergo-1-0`](minds/amazon-ergo-1-0) | `amazon/ergo-1.0` | 2026 | `"enterprise-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/amazon-rerank-v1`](minds/amazon-rerank-v1) | `amazon/rerank-v1` | 2026 | `"rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/amazon-titan-embed-image-v1`](minds/amazon-titan-embed-image-v1) | `amazon/titan-embed-image-v1` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/amazon-titan-embed-text-v1`](minds/amazon-titan-embed-text-v1) | `amazon/titan-embed-text-v1` | 2026 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/amazon-titan-embed-text-v2`](minds/amazon-titan-embed-text-v2) | `amazon/titan-embed-text-v2` | 2026 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/anthropic-claude-fable-5`](minds/anthropic-claude-fable-5) | `anthropic/claude-fable-5` | 2026 | `"hard-coding"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-fable-5-1`](minds/anthropic-claude-fable-5-1) | `anthropic/claude-fable-5.1` | 2026 | `"long-horizon"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-fable-5-2`](minds/anthropic-claude-fable-5-2) | `anthropic/claude-fable-5.2` | 2026 | `"migrations"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-haiku-5-5`](minds/anthropic-claude-haiku-5-5) | `anthropic/claude-haiku-5.5` | 2026 | `"subagents"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-mythos-5`](minds/anthropic-claude-mythos-5) | `anthropic/claude-mythos-5` | 2026 | `"cyber-audit"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-mythos-5-1`](minds/anthropic-claude-mythos-5-1) | `anthropic/claude-mythos-5.1` | 2026 | `"cyber-defense"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-mythos-5-2`](minds/anthropic-claude-mythos-5-2) | `anthropic/claude-mythos-5.2` | 2026 | `"cyber-bio"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-4-6`](minds/anthropic-claude-opus-4-6) | `anthropic/claude-opus-4.6` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-4-7`](minds/anthropic-claude-opus-4-7) | `anthropic/claude-opus-4.7` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-4-8`](minds/anthropic-claude-opus-4-8) | `anthropic/claude-opus-4.8` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-opus-5`](minds/anthropic-claude-opus-5) | `anthropic/claude-opus-5` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-sonnet-4-6`](minds/anthropic-claude-sonnet-4-6) | `anthropic/claude-sonnet-4.6` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-sonnet-5`](minds/anthropic-claude-sonnet-5) | `anthropic/claude-sonnet-5` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/anthropic-claude-sonnet-5-5`](minds/anthropic-claude-sonnet-5-5) | `anthropic/claude-sonnet-5.5` | 2026 | `"features"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/baidu-ernie-5-5-flash-preview`](minds/baidu-ernie-5-5-flash-preview) | `baidu/ernie-5.5-flash-preview` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/baidu-ernie-light-dt-1-0-intl`](minds/baidu-ernie-light-dt-1-0-intl) | `baidu/ernie-light-dt-1.0-intl` | 2026 | `"general-agent"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/black-forest-labs-flux-2-klein-4b`](minds/black-forest-labs-flux-2-klein-4b) | `black-forest-labs/flux.2-klein-4b` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-3-1-image`](minds/black-forest-labs-flux-3-1-image) | `black-forest-labs/flux-3-1-image` | 2026 | `"multi-ref"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-3-1-video`](minds/black-forest-labs-flux-3-1-video) | `black-forest-labs/flux-3-1-video` | 2026 | `"multimodal-video"` | `/api/v1/videos` | `text->video` |
| [`minds/black-forest-labs-flux-3-image`](minds/black-forest-labs-flux-3-image) | `black-forest-labs/flux-3-image` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-3-image-klein`](minds/black-forest-labs-flux-3-image-klein) | `black-forest-labs/flux-3-image-klein` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/black-forest-labs-flux-3-video`](minds/black-forest-labs-flux-3-video) | `black-forest-labs/flux-3-video` | 2026 | `"video-gen"` | `/api/v1/videos` | `text->video` |
| [`minds/black-forest-labs-flux-video-edit`](minds/black-forest-labs-flux-video-edit) | `black-forest-labs/flux-video-edit` | 2026 | `"fast-video-edit"` | `/api/v1/videos` | `text+video->video` |
| [`minds/black-forest-labs-flux-video-upscale`](minds/black-forest-labs-flux-video-upscale) | `black-forest-labs/flux-video-upscale` | 2026 | `"video-upscale"` | `/api/v1/videos` | `video->video` |
| [`minds/bytedance-seed-seed-2-0-lite`](minds/bytedance-seed-seed-2-0-lite) | `bytedance-seed/seed-2.0-lite` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/bytedance-seed-seed-2-0-mini`](minds/bytedance-seed-seed-2-0-mini) | `bytedance-seed/seed-2.0-mini` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/bytedance-seed-seed-2-1-turbo`](minds/bytedance-seed-seed-2-1-turbo) | `bytedance-seed/seed-2-1-turbo` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/bytedance-seed-seedream-5-0-flash`](minds/bytedance-seed-seedream-5-0-flash) | `bytedance-seed/seedream-5-0-flash` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/bytedance-seed-seedream-5-0-lite`](minds/bytedance-seed-seedream-5-0-lite) | `bytedance-seed/seedream-5-0-lite` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/bytedance-seed-seedream-5-0-pro`](minds/bytedance-seed-seedream-5-0-pro) | `bytedance-seed/seedream-5-0-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/bytedance-seed-seedream-5-5`](minds/bytedance-seed-seedream-5-5) | `bytedance-seed/seedream-5-5` | 2026 | `"multi-image-edit"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/bytedance-seedance-2-0`](minds/bytedance-seedance-2-0) | `bytedance/seedance-2.0` | 2026 | `"video-gen"` | `/api/v1/videos` | `text->video` |
| [`minds/bytedance-seedance-2-0-fast`](minds/bytedance-seedance-2-0-fast) | `bytedance/seedance-2.0-fast` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/bytedance-seedance-2-0-mini`](minds/bytedance-seedance-2-0-mini) | `bytedance/seedance-2.0-mini` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/bytedance-seedance-2-5`](minds/bytedance-seedance-2-5) | `bytedance/seedance-2.5` | 2026 | `"story-video"` | `/api/v1/videos` | `text->video` |
| [`minds/bytedance-seedance-2-5-flash`](minds/bytedance-seedance-2-5-flash) | `bytedance/seedance-2.5-flash` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/cohere-command-a-plus`](minds/cohere-command-a-plus) | `cohere/command-a-plus` | 2026 | `"strict-tools"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/cohere-embed-5-fast`](minds/cohere-embed-5-fast) | `cohere/embed-5-fast` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/cohere-embed-5-pro`](minds/cohere-embed-5-pro) | `cohere/embed-5-pro` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/cohere-embed-english-v3-0`](minds/cohere-embed-english-v3-0) | `cohere/embed-english-v3.0` | 2026 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/cohere-embed-multilingual-v3-0`](minds/cohere-embed-multilingual-v3-0) | `cohere/embed-multilingual-v3.0` | 2026 | `"multilingual-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/cohere-rerank-4-fast`](minds/cohere-rerank-4-fast) | `cohere/rerank-4-fast` | 2026 | `"fast-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/cohere-rerank-4-pro`](minds/cohere-rerank-4-pro) | `cohere/rerank-4-pro` | 2026 | `"pro-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/cohere-rerank-5-fast`](minds/cohere-rerank-5-fast) | `cohere/rerank-5-fast` | 2026 | `"fast-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/cohere-rerank-5-pro`](minds/cohere-rerank-5-pro) | `cohere/rerank-5-pro` | 2026 | `"pro-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/cohere-rerank-v3-5`](minds/cohere-rerank-v3-5) | `cohere/rerank-v3.5` | 2026 | `"rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/deepseek-deepseek-v4-1-flash`](minds/deepseek-deepseek-v4-1-flash) | `deepseek/deepseek-v4.1-flash` | 2026 | `"ced-moe"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/deepseek-deepseek-v4-1-flash-1017`](minds/deepseek-deepseek-v4-1-flash-1017) | `deepseek/deepseek-v4.1-flash-1017` | 2026 | `"value-agents"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/deepseek-deepseek-v4-1-flash-1214`](minds/deepseek-deepseek-v4-1-flash-1214) | `deepseek/deepseek-v4.1-flash-1214` | 2026 | `"computer-use"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/deepseek-deepseek-v4-flash`](minds/deepseek-deepseek-v4-flash) | `deepseek/deepseek-v4-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v4-flash-0731`](minds/deepseek-deepseek-v4-flash-0731) | `deepseek/deepseek-v4-flash-0731` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v4-flash-vision-exp`](minds/deepseek-deepseek-v4-flash-vision-exp) | `deepseek/deepseek-v4-flash-vision-exp` | 2026 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/deepseek-deepseek-v4-pro`](minds/deepseek-deepseek-v4-pro) | `deepseek/deepseek-v4-pro` | 2026 | `"open-flagship"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/deepseek-deepseek-v4-pro-0813`](minds/deepseek-deepseek-v4-pro-0813) | `deepseek/deepseek-v4-pro-0813` | 2026 | `"open-frontier"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/elorian-glimpse`](minds/elorian-glimpse) | `elorian/glimpse` | 2026 | `"physical-vision"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/fireworks-ember-1`](minds/fireworks-ember-1) | `fireworks/ember-1` | 2026 | `"short-cot"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/google-gemini-3-1-flash-image`](minds/google-gemini-3-1-flash-image) | `google/gemini-3.1-flash-image` | 2026 | `"fast-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-3-1-flash-image-preview`](minds/google-gemini-3-1-flash-image-preview) | `google/gemini-3.1-flash-image-preview` | 2026 | `"fast-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-3-1-flash-lite`](minds/google-gemini-3-1-flash-lite) | `google/gemini-3.1-flash-lite` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-1-flash-lite-image`](minds/google-gemini-3-1-flash-lite-image) | `google/gemini-3.1-flash-lite-image` | 2026 | `"fast-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-3-1-flash-lite-preview`](minds/google-gemini-3-1-flash-lite-preview) | `google/gemini-3.1-flash-lite-preview` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-1-pro-preview`](minds/google-gemini-3-1-pro-preview) | `google/gemini-3.1-pro-preview` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-1-pro-preview-customtools`](minds/google-gemini-3-1-pro-preview-customtools) | `google/gemini-3.1-pro-preview-customtools` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-5-flash`](minds/google-gemini-3-5-flash) | `google/gemini-3.5-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-5-flash-lite`](minds/google-gemini-3-5-flash-lite) | `google/gemini-3.5-flash-lite` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-6-flash`](minds/google-gemini-3-6-flash) | `google/gemini-3.6-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-7-flash`](minds/google-gemini-3-7-flash) | `google/gemini-3.7-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-8-flash`](minds/google-gemini-3-8-flash) | `google/gemini-3.8-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-3-pro-image`](minds/google-gemini-3-pro-image) | `google/gemini-3-pro-image` | 2026 | `"pro-image"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-4-argon`](minds/google-gemini-4-argon) | `google/gemini-4-argon` | 2026 | `"math-reasoning"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-4-carbon`](minds/google-gemini-4-carbon) | `google/gemini-4-carbon` | 2026 | `"science"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-4-hydrogen`](minds/google-gemini-4-hydrogen) | `google/gemini-4-hydrogen` | 2026 | `"high-throughput"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/google-gemini-embedding-2`](minds/google-gemini-embedding-2) | `google/gemini-embedding-2` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image+file+audio+video->embeddings` |
| [`minds/google-gemini-embedding-2-preview`](minds/google-gemini-embedding-2-preview) | `google/gemini-embedding-2-preview` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image+file+audio+video->embeddings` |
| [`minds/google-gemini-nano-banana-2-1`](minds/google-gemini-nano-banana-2-1) | `google/gemini-nano-banana-2.1` | 2026 | `"image-edit"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-nano-banana-3`](minds/google-gemini-nano-banana-3) | `google/gemini-nano-banana-3` | 2026 | `"alpha-layers"` | `/api/v1/chat/completions` | `text+image->text+image` |
| [`minds/google-gemini-omni-1-1-flash`](minds/google-gemini-omni-1-1-flash) | `google/gemini-omni-1.1-flash` | 2026 | `"clip-edit"` | `/api/v1/chat/completions` | `text+image+video->text+video` |
| [`minds/google-gemini-omni-1-2-flash`](minds/google-gemini-omni-1-2-flash) | `google/gemini-omni-1.2-flash` | 2026 | `"omni-video"` | `/api/v1/chat/completions` | `text+image+video->text+video` |
| [`minds/google-gemma-4-26b-a4b-it`](minds/google-gemma-4-26b-a4b-it) | `google/gemma-4-26b-a4b-it` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/google-gemma-4-31b-it`](minds/google-gemma-4-31b-it) | `google/gemma-4-31b-it` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/google-lyria-3-clip-preview`](minds/google-lyria-3-clip-preview) | `google/lyria-3-clip-preview` | 2026 | `"music-clips"` | `/api/v1/chat/completions` | `text+image->text+audio` |
| [`minds/google-lyria-3-pro-preview`](minds/google-lyria-3-pro-preview) | `google/lyria-3-pro-preview` | 2026 | `"music"` | `/api/v1/chat/completions` | `text+image->text+audio` |
| [`minds/google-veo-3-1`](minds/google-veo-3-1) | `google/veo-3.1` | 2026 | `"cinema-audio"` | `/api/v1/videos` | `text->video` |
| [`minds/google-veo-3-1-fast`](minds/google-veo-3-1-fast) | `google/veo-3.1-fast` | 2026 | `"fast-cinema"` | `/api/v1/videos` | `text->video` |
| [`minds/google-veo-3-1-lite`](minds/google-veo-3-1-lite) | `google/veo-3.1-lite` | 2026 | `"volume-video"` | `/api/v1/videos` | `text->video` |
| [`minds/heygen-avatar-iv`](minds/heygen-avatar-iv) | `heygen/avatar-iv` | 2026 | `"photo-lipsync"` | `/api/v1/videos` | `image+audio->video` |
| [`minds/heygen-heygen-avatar-6`](minds/heygen-heygen-avatar-6) | `heygen/heygen-avatar-6` | 2026 | `"avatars"` | `/api/v1/videos` | `audio->video` |
| [`minds/heygen-heygen-avatar-6-turbo`](minds/heygen-heygen-avatar-6-turbo) | `heygen/heygen-avatar-6-turbo` | 2026 | `"fast-avatars"` | `/api/v1/videos` | `audio->video` |
| [`minds/heygen-heygen-video-1`](minds/heygen-heygen-video-1) | `heygen/heygen-video-1` | 2026 | `"av-video"` | `/api/v1/videos` | `text->video` |
| [`minds/ibm-granite-granite-4-2-8b`](minds/ibm-granite-granite-4-2-8b) | `ibm-granite/granite-4.2-8b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/inclusionai-ling-3-0-flash`](minds/inclusionai-ling-3-0-flash) | `inclusionai/ling-3.0-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/inclusionai-ling-3-0-flash-vl`](minds/inclusionai-ling-3-0-flash-vl) | `inclusionai/ling-3.0-flash-vl` | 2026 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/inclusionai-ling-3-1-flash`](minds/inclusionai-ling-3-1-flash) | `inclusionai/ling-3.1-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/inclusionai-ling-3-2-air`](minds/inclusionai-ling-3-2-air) | `inclusionai/ling-3.2-air` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/inclusionai-ling-3-2-flash`](minds/inclusionai-ling-3-2-flash) | `inclusionai/ling-3.2-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/inclusionai-lingsante-3-1-air-vl`](minds/inclusionai-lingsante-3-1-air-vl) | `inclusionai/lingsante-3.1-air-vl` | 2026 | `"medical"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/inference-net-schematron-v2-small`](minds/inference-net-schematron-v2-small) | `inference-net/schematron-v2-small` | 2026 | `"schema-extract"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/inference-net-schematron-v2-turbo`](minds/inference-net-schematron-v2-turbo) | `inference-net/schematron-v2-turbo` | 2026 | `"html-json"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/krea-k3-edit`](minds/krea-k3-edit) | `krea/k3-edit` | 2026 | `"ref8-edit"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/krea-krea-2-large`](minds/krea-krea-2-large) | `krea/krea-2-large` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/krea-krea-2-medium`](minds/krea-krea-2-medium) | `krea/krea-2-medium` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/krea-krea-2-medium-turbo`](minds/krea-krea-2-medium-turbo) | `krea/krea-2-medium-turbo` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/kt-midm-k-3-0-pro`](minds/kt-midm-k-3-0-pro) | `kt/midm-k-3.0-pro` | 2026 | `"mamba-hybrid"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/liquid-lfm-2-5-24b-a2b`](minds/liquid-lfm-2-5-24b-a2b) | `liquid/lfm-2.5-24b-a2b` | 2026 | `"liquid-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/liquid-lfm-3-1-7b`](minds/liquid-lfm-3-1-7b) | `liquid/lfm-3-1.7b` | 2026 | `"edge-256k"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/meta-muse-ember`](minds/meta-muse-ember) | `meta/muse-ember` | 2026 | `"agent-loop"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/meta-muse-ember-1-1-free`](minds/meta-muse-ember-1-1-free) | `meta/muse-ember-1.1:free` | 2026 | `"free-subagents"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/meta-muse-glimmer-30b`](minds/meta-muse-glimmer-30b) | `meta/muse-glimmer-30b` | 2026 | `"agent-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/meta-muse-image`](minds/meta-muse-image) | `meta/muse-image` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/meta-muse-spark-1-1`](minds/meta-muse-spark-1-1) | `meta/muse-spark-1.1` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/meta-muse-spark-1-2`](minds/meta-muse-spark-1-2) | `meta/muse-spark-1.2` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/meta-muse-spark-1-2-contributor`](minds/meta-muse-spark-1-2-contributor) | `meta/muse-spark-1.2-contributor` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/meta-muse-spark-1-3`](minds/meta-muse-spark-1-3) | `meta/muse-spark-1.3` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/meta-muse-spark-1-3-contributor`](minds/meta-muse-spark-1-3-contributor) | `meta/muse-spark-1.3-contributor` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+file+video->text` |
| [`minds/meta-muse-spark-open`](minds/meta-muse-spark-open) | `meta/muse-spark-open` | 2026 | `"first-shot"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/meta-muse-wonder`](minds/meta-muse-wonder) | `meta/muse-wonder` | 2026 | `"omni-reasoning"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/microsoft-mai-image-2-6`](minds/microsoft-mai-image-2-6) | `microsoft/mai-image-2.6` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/microsoft-mai-image-2-6-flash`](minds/microsoft-mai-image-2-6-flash) | `microsoft/mai-image-2.6-flash` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/microsoft-mai-image-2-7`](minds/microsoft-mai-image-2-7) | `microsoft/mai-image-2.7` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/microsoft-mai-image-2-7-flash`](minds/microsoft-mai-image-2-7-flash) | `microsoft/mai-image-2.7-flash` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/minimax-hailuo-2-3`](minds/minimax-hailuo-2-3) | `minimax/hailuo-2.3` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/minimax-hailuo-3`](minds/minimax-hailuo-3) | `minimax/hailuo-3` | 2026 | `"open-video"` | `/api/v1/videos` | `text->video` |
| [`minds/minimax-hailuo-3-max`](minds/minimax-hailuo-3-max) | `minimax/hailuo-3-max` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/minimax-minimax-h3-image`](minds/minimax-minimax-h3-image) | `minimax/minimax-h3-image` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/minimax-minimax-h3-image-highspeed`](minds/minimax-minimax-h3-image-highspeed) | `minimax/minimax-h3-image-highspeed` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/minimax-minimax-m2-5`](minds/minimax-minimax-m2-5) | `minimax/minimax-m2.5` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/minimax-minimax-m2-7`](minds/minimax-minimax-m2-7) | `minimax/minimax-m2.7` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/minimax-minimax-m3`](minds/minimax-minimax-m3) | `minimax/minimax-m3` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/minimax-minimax-m3-1-flash`](minds/minimax-minimax-m3-1-flash) | `minimax/minimax-m3.1-flash` | 2026 | `"cyber-flash"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/minimax-minimax-m4`](minds/minimax-minimax-m4) | `minimax/minimax-m4` | 2026 | `"open-2t-moe"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/mistralai-mistral-large-4-0`](minds/mistralai-mistral-large-4-0) | `mistralai/mistral-large-4-0` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-mistral-medium-3-5`](minds/mistralai-mistral-medium-3-5) | `mistralai/mistral-medium-3-5` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/mistralai-mistral-small-2603`](minds/mistralai-mistral-small-2603) | `mistralai/mistral-small-2603` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mistralai-pixtral-large-2502`](minds/mistralai-pixtral-large-2502) | `mistralai/pixtral-large-2502` | 2026 | `"vision-vl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/mongodb-rerank-2-5`](minds/mongodb-rerank-2-5) | `mongodb/rerank-2.5` | 2026 | `"rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/mongodb-rerank-2-5-lite`](minds/mongodb-rerank-2-5-lite) | `mongodb/rerank-2.5-lite` | 2026 | `"fast-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/mongodb-rerank-3`](minds/mongodb-rerank-3) | `mongodb/rerank-3` | 2026 | `"pro-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/mongodb-rerank-3-lite`](minds/mongodb-rerank-3-lite) | `mongodb/rerank-3-lite` | 2026 | `"fast-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/mongodb-voyage-4`](minds/mongodb-voyage-4) | `mongodb/voyage-4` | 2026 | `"matryoshka-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mongodb-voyage-4-large`](minds/mongodb-voyage-4-large) | `mongodb/voyage-4-large` | 2026 | `"matryoshka-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mongodb-voyage-4-lite`](minds/mongodb-voyage-4-lite) | `mongodb/voyage-4-lite` | 2026 | `"matryoshka-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mongodb-voyage-code-4`](minds/mongodb-voyage-code-4) | `mongodb/voyage-code-4` | 2026 | `"code-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/mongodb-voyage-multimodal-3-5`](minds/mongodb-voyage-multimodal-3-5) | `mongodb/voyage-multimodal-3.5` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/moonshotai-kimi-k2-5`](minds/moonshotai-kimi-k2-5) | `moonshotai/kimi-k2.5` | 2026 | `"visual-code"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/moonshotai-kimi-k2-6`](minds/moonshotai-kimi-k2-6) | `moonshotai/kimi-k2.6` | 2026 | `"ui-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/moonshotai-kimi-k2-7-code`](minds/moonshotai-kimi-k2-7-code) | `moonshotai/kimi-k2.7-code` | 2026 | `"long-code"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/moonshotai-kimi-k3`](minds/moonshotai-kimi-k3) | `moonshotai/kimi-k3` | 2026 | `"open-3t"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/moonshotai-kimi-k3-1-pro`](minds/moonshotai-kimi-k3-1-pro) | `moonshotai/kimi-k3.1-pro` | 2026 | `"cad-3d"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/motif-technologies-motif-3`](minds/motif-technologies-motif-3) | `motif-technologies/motif-3` | 2026 | `"korean-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nvidia-nemotron-3-5-embed-1b`](minds/nvidia-nemotron-3-5-embed-1b) | `nvidia/nemotron-3.5-embed-1b` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/nvidia-nemotron-3-5-embed-8b-free`](minds/nvidia-nemotron-3-5-embed-8b-free) | `nvidia/nemotron-3.5-embed-8b:free` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/nvidia-nemotron-3-5-lightning`](minds/nvidia-nemotron-3-5-lightning) | `nvidia/nemotron-3.5-lightning` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nvidia-nemotron-3-5-rerank-8b`](minds/nvidia-nemotron-3-5-rerank-8b) | `nvidia/nemotron-3.5-rerank-8b` | 2026 | `"pro-rerank"` | `/api/v1/rerank` | `text+image->rerank` |
| [`minds/nvidia-nemotron-3-5-super-vl`](minds/nvidia-nemotron-3-5-super-vl) | `nvidia/nemotron-3.5-super-vl` | 2026 | `"doc-gui-vl"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/nvidia-nemotron-3-nano-omni-30b-a3b-reasoning-free`](minds/nvidia-nemotron-3-nano-omni-30b-a3b-reasoning-free) | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/nvidia-nemotron-3-super-120b-a12b`](minds/nvidia-nemotron-3-super-120b-a12b) | `nvidia/nemotron-3-super-120b-a12b` | 2026 | `"sparse-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nvidia-nemotron-3-ultra-550b-a55b`](minds/nvidia-nemotron-3-ultra-550b-a55b) | `nvidia/nemotron-3-ultra-550b-a55b` | 2026 | `"open-flagship"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/nvidia-switchyard`](minds/nvidia-switchyard) | `nvidia/switchyard` | 2026 | `"cost-router"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openai-gpt-5-2-codex`](minds/openai-gpt-5-2-codex) | `openai/gpt-5.2-codex` | 2026 | `"agentic-coding"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openai-gpt-5-3-codex`](minds/openai-gpt-5-3-codex) | `openai/gpt-5.3-codex` | 2026 | `"agentic-coding"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-4`](minds/openai-gpt-5-4) | `openai/gpt-5.4` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-4-image-2`](minds/openai-gpt-5-4-image-2) | `openai/gpt-5.4-image-2` | 2026 | `"image-gen"` | `/api/v1/chat/completions` | `text+image+file->text+image` |
| [`minds/openai-gpt-5-4-mini`](minds/openai-gpt-5-4-mini) | `openai/gpt-5.4-mini` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-4-nano`](minds/openai-gpt-5-4-nano) | `openai/gpt-5.4-nano` | 2026 | `"ultra-fast"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-4-pro`](minds/openai-gpt-5-4-pro) | `openai/gpt-5.4-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-5`](minds/openai-gpt-5-5) | `openai/gpt-5.5` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-5-pro`](minds/openai-gpt-5-5-pro) | `openai/gpt-5.5-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-cyber`](minds/openai-gpt-5-6-cyber) | `openai/gpt-5.6-cyber` | 2026 | `"vulns"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openai-gpt-5-6-luna`](minds/openai-gpt-5-6-luna) | `openai/gpt-5.6-luna` | 2026 | `"frontier-tier"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-luna-pro`](minds/openai-gpt-5-6-luna-pro) | `openai/gpt-5.6-luna-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-sol`](minds/openai-gpt-5-6-sol) | `openai/gpt-5.6-sol` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-sol-pro`](minds/openai-gpt-5-6-sol-pro) | `openai/gpt-5.6-sol-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-terra`](minds/openai-gpt-5-6-terra) | `openai/gpt-5.6-terra` | 2026 | `"frontier-tier"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-5-6-terra-pro`](minds/openai-gpt-5-6-terra-pro) | `openai/gpt-5.6-terra-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-1-sol`](minds/openai-gpt-6-1-sol) | `openai/gpt-6.1-sol` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-1-sol-pro`](minds/openai-gpt-6-1-sol-pro) | `openai/gpt-6.1-sol-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-1-terra`](minds/openai-gpt-6-1-terra) | `openai/gpt-6.1-terra` | 2026 | `"frontier-tier"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-1-terra-pro`](minds/openai-gpt-6-1-terra-pro) | `openai/gpt-6.1-terra-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-2-astra`](minds/openai-gpt-6-2-astra) | `openai/gpt-6.2-astra` | 2026 | `"engineering"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-2-astra-pro`](minds/openai-gpt-6-2-astra-pro) | `openai/gpt-6.2-astra-pro` | 2026 | `"deep-engineering"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-2-sol-pro`](minds/openai-gpt-6-2-sol-pro) | `openai/gpt-6.2-sol-pro` | 2026 | `"workhorse-pro"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-3-astra`](minds/openai-gpt-6-3-astra) | `openai/gpt-6.3-astra` | 2026 | `"worlds"` | `/api/v1/chat/completions` | `text+image+file+audio->text` |
| [`minds/openai-gpt-6-astra`](minds/openai-gpt-6-astra) | `openai/gpt-6-astra` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-astra-pro`](minds/openai-gpt-6-astra-pro) | `openai/gpt-6-astra-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-luna`](minds/openai-gpt-6-luna) | `openai/gpt-6-luna` | 2026 | `"frontier-tier"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-luna-pro`](minds/openai-gpt-6-luna-pro) | `openai/gpt-6-luna-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-sol`](minds/openai-gpt-6-sol) | `openai/gpt-6-sol` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-6-sol-pro`](minds/openai-gpt-6-sol-pro) | `openai/gpt-6-sol-pro` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-audio`](minds/openai-gpt-audio) | `openai/gpt-audio` | 2026 | `"voice"` | `/api/v1/chat/completions` | `text+audio->text+audio` |
| [`minds/openai-gpt-audio-mini`](minds/openai-gpt-audio-mini) | `openai/gpt-audio-mini` | 2026 | `"voice-mini"` | `/api/v1/chat/completions` | `text+audio->text+audio` |
| [`minds/openai-gpt-chat-latest`](minds/openai-gpt-chat-latest) | `openai/gpt-chat-latest` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/openai-gpt-image-2`](minds/openai-gpt-image-2) | `openai/gpt-image-2` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/openai-gpt-image-2-5-flare`](minds/openai-gpt-image-2-5-flare) | `openai/gpt-image-2.5-flare` | 2026 | `"rapid-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/openai-gpt-image-2-5-sunburst`](minds/openai-gpt-image-2-5-sunburst) | `openai/gpt-image-2.5-sunburst` | 2026 | `"detail-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/openai-gpt-image-2-6-flare`](minds/openai-gpt-image-2-6-flare) | `openai/gpt-image-2.6-flare` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/openai-gpt-image-2-6-sunburst`](minds/openai-gpt-image-2-6-sunburst) | `openai/gpt-image-2.6-sunburst` | 2026 | `"dense-layouts"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/openrouter-auto`](minds/openrouter-auto) | `openrouter/auto` | 2026 | `"image-gen"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text+image` |
| [`minds/openrouter-auto-beta`](minds/openrouter-auto-beta) | `openrouter/auto-beta` | 2026 | `"image-gen"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text+image` |
| [`minds/openrouter-auto-code`](minds/openrouter-auto-code) | `openrouter/auto-code` | 2026 | `"image-gen"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text+image` |
| [`minds/openrouter-free`](minds/openrouter-free) | `openrouter/free` | 2026 | `"free-router"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/openrouter-fusion`](minds/openrouter-fusion) | `openrouter/fusion` | 2026 | `"ensemble-fusion"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/openrouter-pareto-code`](minds/openrouter-pareto-code) | `openrouter/pareto-code` | 2026 | `"code-router"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/particle-ai-particle-1`](minds/particle-ai-particle-1) | `particle-ai/particle-1` | 2026 | `"token-efficient"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/perceptron-perceptron-mk1`](minds/perceptron-perceptron-mk1) | `perceptron/perceptron-mk1` | 2026 | `"spatial-boxes"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/perceptron-perceptron-mk1-5`](minds/perceptron-perceptron-mk1-5) | `perceptron/perceptron-mk1.5` | 2026 | `"embodied"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/perplexity-pplx-embed-v1-0-6b`](minds/perplexity-pplx-embed-v1-0-6b) | `perplexity/pplx-embed-v1-0.6b` | 2026 | `"compact-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/perplexity-pplx-embed-v1-4b`](minds/perplexity-pplx-embed-v1-4b) | `perplexity/pplx-embed-v1-4b` | 2026 | `"dense-embed"` | `/api/v1/embeddings` | `text->embeddings` |
| [`minds/perplexity-pplx-embed-v2-context-0-6b`](minds/perplexity-pplx-embed-v2-context-0-6b) | `perplexity/pplx-embed-v2-context-0.6b` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/perplexity-pplx-embed-v2-context-9b`](minds/perplexity-pplx-embed-v2-context-9b) | `perplexity/pplx-embed-v2-context-9b` | 2026 | `"multimodal-embed"` | `/api/v1/embeddings` | `text+image->embeddings` |
| [`minds/prism-ml-ternary-bonsai-2-27b`](minds/prism-ml-ternary-bonsai-2-27b) | `prism-ml/ternary-bonsai-2-27b` | 2026 | `"ternary"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/prism-ml-ternary-bonsai-2-9b`](minds/prism-ml-ternary-bonsai-2-9b) | `prism-ml/ternary-bonsai-2-9b` | 2026 | `"ternary-edge"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen-image-2-1-pro`](minds/qwen-qwen-image-2-1-pro) | `qwen/qwen-image-2.1-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/qwen-qwen-image-2-1-turbo`](minds/qwen-qwen-image-2-1-turbo) | `qwen/qwen-image-2.1-turbo` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/qwen-qwen-image-3`](minds/qwen-qwen-image-3) | `qwen/qwen-image-3` | 2026 | `"text-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/qwen-qwen-image-3-pro`](minds/qwen-qwen-image-3-pro) | `qwen/qwen-image-3-pro` | 2026 | `"micro-text"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/qwen-qwen3-5-122b-a10b`](minds/qwen-qwen3-5-122b-a10b) | `qwen/qwen3.5-122b-a10b` | 2026 | `"sparse-moe"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-27b`](minds/qwen-qwen3-5-27b) | `qwen/qwen3.5-27b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-35b-a3b`](minds/qwen-qwen3-5-35b-a3b) | `qwen/qwen3.5-35b-a3b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-397b-a17b`](minds/qwen-qwen3-5-397b-a17b) | `qwen/qwen3.5-397b-a17b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-9b`](minds/qwen-qwen3-5-9b) | `qwen/qwen3.5-9b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-flash-02-23`](minds/qwen-qwen3-5-flash-02-23) | `qwen/qwen3.5-flash-02-23` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-plus-02-15`](minds/qwen-qwen3-5-plus-02-15) | `qwen/qwen3.5-plus-02-15` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-5-plus-20260420`](minds/qwen-qwen3-5-plus-20260420) | `qwen/qwen3.5-plus-20260420` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-6-27b`](minds/qwen-qwen3-6-27b) | `qwen/qwen3.6-27b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-6-35b-a3b`](minds/qwen-qwen3-6-35b-a3b) | `qwen/qwen3.6-35b-a3b` | 2026 | `"edge-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-6-flash`](minds/qwen-qwen3-6-flash) | `qwen/qwen3.6-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-6-plus`](minds/qwen-qwen3-6-plus) | `qwen/qwen3.6-plus` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-7-flash`](minds/qwen-qwen3-7-flash) | `qwen/qwen3.7-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-7-max`](minds/qwen-qwen3-7-max) | `qwen/qwen3.7-max` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-7-plus`](minds/qwen-qwen3-7-plus) | `qwen/qwen3.7-plus` | 2026 | `"daily-driver"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/qwen-qwen3-8-2-4t-a95b`](minds/qwen-qwen3-8-2-4t-a95b) | `qwen/qwen3.8-2.4t-a95b` | 2026 | `"sparse-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-8-flash`](minds/qwen-qwen3-8-flash) | `qwen/qwen3.8-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-8-max-0902`](minds/qwen-qwen3-8-max-0902) | `qwen/qwen3.8-max-0902` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-8-max-prime`](minds/qwen-qwen3-8-max-prime) | `qwen/qwen3.8-max-prime` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen3-8-omni-flash`](minds/qwen-qwen3-8-omni-flash) | `qwen/qwen3.8-omni-flash` | 2026 | `"av-agents"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/qwen-qwen3-coder-next`](minds/qwen-qwen3-coder-next) | `qwen/qwen3-coder-next` | 2026 | `"agentic-coding"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/qwen-qwen3-reranker-0-6b`](minds/qwen-qwen3-reranker-0-6b) | `qwen/qwen3-reranker-0.6b` | 2026 | `"fast-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/qwen-qwen3-reranker-8b`](minds/qwen-qwen3-reranker-8b) | `qwen/qwen3-reranker-8b` | 2026 | `"pro-rerank"` | `/api/v1/rerank` | `text->rerank` |
| [`minds/qwen-qwen4-35b-a3b`](minds/qwen-qwen4-35b-a3b) | `qwen/qwen4-35b-a3b` | 2026 | `"open-sparse"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/qwen-qwen4-max`](minds/qwen-qwen4-max) | `qwen/qwen4-max` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/radixark-daisyrose-27b`](minds/radixark-daisyrose-27b) | `radixark/daisyrose-27b` | 2026 | `"pure-rl"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/recraft-recraft-v2`](minds/recraft-recraft-v2) | `recraft/recraft-v2` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text->image` |
| [`minds/recraft-recraft-v3`](minds/recraft-recraft-v3) | `recraft/recraft-v3` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4`](minds/recraft-recraft-v4) | `recraft/recraft-v4` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1`](minds/recraft-recraft-v4-1) | `recraft/recraft-v4.1` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1-flash`](minds/recraft-recraft-v4-1-flash) | `recraft/recraft-v4.1-flash` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text->image` |
| [`minds/recraft-recraft-v4-1-flash-v2`](minds/recraft-recraft-v4-1-flash-v2) | `recraft/recraft-v4.1-flash-v2` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text->image` |
| [`minds/recraft-recraft-v4-1-pro`](minds/recraft-recraft-v4-1-pro) | `recraft/recraft-v4.1-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1-pro-vector`](minds/recraft-recraft-v4-1-pro-vector) | `recraft/recraft-v4.1-pro-vector` | 2026 | `"pro-vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1-utility`](minds/recraft-recraft-v4-1-utility) | `recraft/recraft-v4.1-utility` | 2026 | `"image-utility"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1-utility-pro`](minds/recraft-recraft-v4-1-utility-pro) | `recraft/recraft-v4.1-utility-pro` | 2026 | `"image-utility"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-1-vector`](minds/recraft-recraft-v4-1-vector) | `recraft/recraft-v4.1-vector` | 2026 | `"vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-pro`](minds/recraft-recraft-v4-pro) | `recraft/recraft-v4-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-pro-vector`](minds/recraft-recraft-v4-pro-vector) | `recraft/recraft-v4-pro-vector` | 2026 | `"vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-styles`](minds/recraft-recraft-v4-styles) | `recraft/recraft-v4-styles` | 2026 | `"style-lock"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-styles-pro`](minds/recraft-recraft-v4-styles-pro) | `recraft/recraft-v4-styles-pro` | 2026 | `"style-lock"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-styles-pro-vector`](minds/recraft-recraft-v4-styles-pro-vector) | `recraft/recraft-v4-styles-pro-vector` | 2026 | `"vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-styles-vector`](minds/recraft-recraft-v4-styles-vector) | `recraft/recraft-v4-styles-vector` | 2026 | `"style-vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recraft-recraft-v4-vector`](minds/recraft-recraft-v4-vector) | `recraft/recraft-v4-vector` | 2026 | `"vectors"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/recursive-flint-v1-1-free`](minds/recursive-flint-v1-1-free) | `recursive/flint-v1.1:free` | 2026 | `"tiny-active-code"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/reflection-beam-1-0-501b-a23b`](minds/reflection-beam-1-0-501b-a23b) | `reflection/beam-1.0-501b-a23b` | 2026 | `"open-501b-code"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/rekaai-reka-edge`](minds/rekaai-reka-edge) | `rekaai/reka-edge` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/ricursiveai-ripple-65b-preview`](minds/ricursiveai-ripple-65b-preview) | `ricursiveai/ripple-65b-preview` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/runway-aleph-2`](minds/runway-aleph-2) | `runway/aleph-2` | 2026 | `"video-edit"` | `/api/v1/videos` | `video->video` |
| [`minds/runway-gen-4-5`](minds/runway-gen-4-5) | `runway/gen-4.5` | 2026 | `"cinema-motion"` | `/api/v1/videos` | `text->video` |
| [`minds/sakana-fugu-max`](minds/sakana-fugu-max) | `sakana/fugu-max` | 2026 | `"fleet-routing"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/sakana-fugu-ultra`](minds/sakana-fugu-ultra) | `sakana/fugu-ultra` | 2026 | `"multi-orchestrator"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/sakana-fugu-ultra-v2`](minds/sakana-fugu-ultra-v2) | `sakana/fugu-ultra-v2` | 2026 | `"orchestration"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/sakana-sakana-namazu`](minds/sakana-sakana-namazu) | `sakana/sakana-namazu` | 2026 | `"orchestration"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/scaledown-extract`](minds/scaledown-extract) | `scaledown/extract` | 2026 | `"extract-only"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/scaledown-summarize`](minds/scaledown-summarize) | `scaledown/summarize` | 2026 | `"compress-text"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/scaledown-toolcall-free`](minds/scaledown-toolcall-free) | `scaledown/toolcall:free` | 2026 | `"tool-only"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/sourceful-riverflow-v2-5-fast`](minds/sourceful-riverflow-v2-5-fast) | `sourceful/riverflow-v2.5-fast` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/sourceful-riverflow-v2-5-pro`](minds/sourceful-riverflow-v2-5-pro) | `sourceful/riverflow-v2.5-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/sourceful-riverflow-v2-6-pro`](minds/sourceful-riverflow-v2-6-pro) | `sourceful/riverflow-v2.6-pro` | 2026 | `"planned-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/sourceful-riverflow-v2-fast`](minds/sourceful-riverflow-v2-fast) | `sourceful/riverflow-v2-fast` | 2026 | `"fast-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/sourceful-riverflow-v2-pro`](minds/sourceful-riverflow-v2-pro) | `sourceful/riverflow-v2-pro` | 2026 | `"pro-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/stepfun-step-3-7-flash`](minds/stepfun-step-3-7-flash) | `stepfun/step-3.7-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/stepfun-step-5`](minds/stepfun-step-5) | `stepfun/step-5` | 2026 | `"agentic-600b"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/tbc-mischief-1`](minds/tbc-mischief-1) | `tbc/mischief-1` | 2026 | `"bio-video"` | `/api/v1/videos` | `text+image->video` |
| [`minds/tencent-hy-image-v3-5-preview`](minds/tencent-hy-image-v3-5-preview) | `tencent/hy-image-v3.5-preview` | 2026 | `"image-gen"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/tencent-hy-mt2-1-8b`](minds/tencent-hy-mt2-1-8b) | `tencent/hy-mt2-1.8b` | 2026 | `"translation"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/tencent-hy-mt2-30b-a3b`](minds/tencent-hy-mt2-30b-a3b) | `tencent/hy-mt2-30b-a3b` | 2026 | `"translation-moe"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/tencent-hy-mt2-7b`](minds/tencent-hy-mt2-7b) | `tencent/hy-mt2-7b` | 2026 | `"translation-7b"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/tencent-hy-world-2-1-panorama`](minds/tencent-hy-world-2-1-panorama) | `tencent/hy-world-2.1-panorama` | 2026 | `"panoramas"` | `/api/v1/images/generations` | `text->image` |
| [`minds/tencent-hy4`](minds/tencent-hy4) | `tencent/hy4` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/tencent-hy4-flash`](minds/tencent-hy4-flash) | `tencent/hy4-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/thinkingmachines-inkling`](minds/thinkingmachines-inkling) | `thinkingmachines/inkling` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+audio->text` |
| [`minds/thinkingmachines-inkling-2-mini`](minds/thinkingmachines-inkling-2-mini) | `thinkingmachines/inkling-2-mini` | 2026 | `"looped-moe"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/thinkingmachines-inkling-2-small`](minds/thinkingmachines-inkling-2-small) | `thinkingmachines/inkling-2-small` | 2026 | `"open-594b-moe"` | `/api/v1/chat/completions` | `text+image->text` |
| [`minds/thinkingmachines-inkling-small`](minds/thinkingmachines-inkling-small) | `thinkingmachines/inkling-small` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text+image+audio->text` |
| [`minds/typesafe-jev-router`](minds/typesafe-jev-router) | `typesafe/jev-router` | 2026 | `"effort-router"` | `/api/v1/chat/completions` | `text+image+file+audio+video->text` |
| [`minds/upstage-solar-mini-4-5`](minds/upstage-solar-mini-4-5) | `upstage/solar-mini-4-5` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/upstage-solar-pro-4-contributor`](minds/upstage-solar-pro-4-contributor) | `upstage/solar-pro-4-contributor` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/upstage-solar-pro4`](minds/upstage-solar-pro4) | `upstage/solar-pro4` | 2026 | `"deep-reasoning"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/writer-palmyra-x5`](minds/writer-palmyra-x5) | `writer/palmyra-x5` | 2026 | `"general-agent"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/x-ai-grok-4-20`](minds/x-ai-grok-4-20) | `x-ai/grok-4.20` | 2026 | `"low-hallucination"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-4-20-multi-agent`](minds/x-ai-grok-4-20-multi-agent) | `x-ai/grok-4.20-multi-agent` | 2026 | `"swarms"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-4-3`](minds/x-ai-grok-4-3) | `x-ai/grok-4.3` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-4-5`](minds/x-ai-grok-4-5) | `x-ai/grok-4.5` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-4-6`](minds/x-ai-grok-4-6) | `x-ai/grok-4.6` | 2026 | `"multimodal-agent"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-4-7`](minds/x-ai-grok-4-7) | `x-ai/grok-4.7` | 2026 | `"research"` | `/api/v1/chat/completions` | `text+image+file->text` |
| [`minds/x-ai-grok-imagine-image-2-0`](minds/x-ai-grok-imagine-image-2-0) | `x-ai/grok-imagine-image-2.0` | 2026 | `"imagine-image"` | `/api/v1/images/generations` | `text+image->image` |
| [`minds/x-ai-grok-imagine-video`](minds/x-ai-grok-imagine-video) | `x-ai/grok-imagine-video` | 2026 | `"video-gen"` | `/api/v1/videos` | `text->video` |
| [`minds/x-ai-grok-imagine-video-1-5`](minds/x-ai-grok-imagine-video-1-5) | `x-ai/grok-imagine-video-1.5` | 2026 | `"directed-video"` | `/api/v1/videos` | `text->video` |
| [`minds/x-ai-grok-imagine-video-1-5-lite`](minds/x-ai-grok-imagine-video-1-5-lite) | `x-ai/grok-imagine-video-1.5-lite` | 2026 | `"fast-video"` | `/api/v1/videos` | `text->video` |
| [`minds/xiaomi-mimo-v2-6-flash`](minds/xiaomi-mimo-v2-6-flash) | `xiaomi/mimo-v2.6-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/xiaomi-mimo-v2-6-flash-mopd`](minds/xiaomi-mimo-v2-6-flash-mopd) | `xiaomi/mimo-v2.6-flash-mopd` | 2026 | `"multi-teacher"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/xiaomi-mimo-v2-6-pro`](minds/xiaomi-mimo-v2-6-pro) | `xiaomi/mimo-v2.6-pro` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/xiaomi-mimo-v2-6-pro-ultraspeed`](minds/xiaomi-mimo-v2-6-pro-ultraspeed) | `xiaomi/mimo-v2.6-pro-ultraspeed` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+audio+video->text` |
| [`minds/z-ai-glm-4-7-flash`](minds/z-ai-glm-4-7-flash) | `z-ai/glm-4.7-flash` | 2026 | `"fast-open"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5`](minds/z-ai-glm-5) | `z-ai/glm-5` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5-1`](minds/z-ai-glm-5-1) | `z-ai/glm-5.1` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5-2`](minds/z-ai-glm-5-2) | `z-ai/glm-5.2` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5-3`](minds/z-ai-glm-5-3) | `z-ai/glm-5.3` | 2026 | `"open-dense"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5-3-flash`](minds/z-ai-glm-5-3-flash) | `z-ai/glm-5.3-flash` | 2026 | `"long-video"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/z-ai-glm-5-3-flashx`](minds/z-ai-glm-5-3-flashx) | `z-ai/glm-5.3-flashx` | 2026 | `"speed-200tps"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/z-ai-glm-5-3-flashx-legal`](minds/z-ai-glm-5-3-flashx-legal) | `z-ai/glm-5.3-flashx-legal` | 2026 | `"legal"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/z-ai-glm-5-3-prime`](minds/z-ai-glm-5-3-prime) | `z-ai/glm-5.3-prime` | 2026 | `"fast-1m"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5-4`](minds/z-ai-glm-5-4) | `z-ai/glm-5.4` | 2026 | `"loop-vision"` | `/api/v1/chat/completions` | `text+image+video->text` |
| [`minds/z-ai-glm-5-turbo`](minds/z-ai-glm-5-turbo) | `z-ai/glm-5-turbo` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text->text` |
| [`minds/z-ai-glm-5v-turbo`](minds/z-ai-glm-5v-turbo) | `z-ai/glm-5v-turbo` | 2026 | `"fast-agent"` | `/api/v1/chat/completions` | `text+image+video->text` |

## DSM-VI-AI Polygraph & x402 v2 Engine (`dsm_vi_ai/`)

The repository retains its full zero-dependency **DSM-VI-AI** behavioral typing engine (`dsm_vi_ai/`, `schemas/`, `shards/`, `specs/DSM-VI-AI.md`, `specs/probes-v3.dsm-vi-ai.json`, `tests/test_shards.py`) serving content-addressed `dsm6ai:*` shards over HTTP-native **x402 v2** (`/.well-known/x402`, `/supported`, `/discovery/resources`, `/shards/<caip2_id>`, `/verify`, `/settle`).

## Companion Repositories

- [`wetwarehq/machines`](https://github.com/wetwarehq/machines) — formalizations of theoretical, computational, discovery, and physical machines.
- [`wetwarehq/media`](https://github.com/wetwarehq/media) — formalizations of media (structured substrates of freedom).
