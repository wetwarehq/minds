# VoyageAI by MongoDB: rerank-2.5-lite — Manifest

`mongodb/rerank-2.5-lite` is a hosted proprietary artificial mind from `mongodb` whose signature capability spike on the jagged frontier is **`"fast-rerank"`**: Low-latency retrieval reranker (mongodb/rerank-2.5-lite).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `VoyageAI by MongoDB: rerank-2.5-lite` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{fast-rerank}`$):** the concrete capability peak where routing to `mongodb/rerank-2.5-lite` beats generic alternatives — *Low-latency retrieval reranker (mongodb/rerank-2.5-lite).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/rerank`, modality `text->rerank`, `32,000`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'mongodb/rerank-2.5-lite', "fast-rerank" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `0.02 USD/1M`, completion `0.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/rerank` payload for `mongodb/rerank-2.5-lite` (`modality=text->rerank`, `32,000`-token context, prompt `0.02 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"fast-rerank"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`fast-rerank`** over modality `text->rerank` can address `mongodb/rerank-2.5-lite` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A bi-encoder embedding model scores queries and documents independently, whereas `VoyageAI by MongoDB: rerank-2.5-lite` performs cross-encoded query-document scoring (`fast-rerank`).
- **What you can predict:** Routing `fast-rerank`-heavy workloads to `mongodb/rerank-2.5-lite` exploits its post-training specialization directly; routing tasks outside `text->rerank` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `VoyageAI by MongoDB: rerank-2.5-lite` as a specialist mind whose standout superpower is **`fast-rerank`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `mongodb/rerank-2.5-lite` for `fast-rerank` over `text->rerank` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
