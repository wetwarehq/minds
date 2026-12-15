# BAAI: bge-m3 — Manifest

`baai/bge-m3` is a open-weight artificial mind from `baai` whose signature capability spike on the jagged frontier is **`"multilingual-embed"`**: Cross-lingual dense vector retrieval (baai/bge-m3).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `BAAI: bge-m3` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{multilingual-embed}`$):** the concrete capability peak where routing to `baai/bge-m3` beats generic alternatives — *Cross-lingual dense vector retrieval (baai/bge-m3).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/embeddings`, modality `text->embeddings`, `8,194`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'baai/bge-m3', "multilingual-embed" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.01 USD/1M`, completion `0.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/embeddings` payload for `baai/bge-m3` (`modality=text->embeddings`, `8,194`-token context, prompt `0.01 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"multilingual-embed"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`multilingual-embed`** over modality `text->embeddings` can address `baai/bge-m3` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A generative chat LLM is orders of magnitude too slow and non-metric for nearest-neighbor vector search, whereas `BAAI: bge-m3` maps inputs directly into a metric retrieval space (`multilingual-embed`).
- **What you can predict:** Routing `multilingual-embed`-heavy workloads to `baai/bge-m3` exploits its post-training specialization directly; routing tasks outside `text->embeddings` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `BAAI: bge-m3` as a specialist mind whose standout superpower is **`multilingual-embed`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `baai/bge-m3` for `multilingual-embed` over `text->embeddings` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
