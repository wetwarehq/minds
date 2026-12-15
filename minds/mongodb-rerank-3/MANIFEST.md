# VoyageAI by MongoDB: rerank-3 — Manifest

`mongodb/rerank-3` is a hosted proprietary artificial mind from `mongodb` whose signature capability spike on the jagged frontier is **`"pro-rerank"`**: High-precision RAG document reranker (mongodb/rerank-3).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `VoyageAI by MongoDB: rerank-3` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{pro-rerank}`$):** the concrete capability peak where routing to `mongodb/rerank-3` beats generic alternatives — *High-precision RAG document reranker (mongodb/rerank-3).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/rerank`, modality `text->rerank`, `32,000`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'mongodb/rerank-3', "pro-rerank" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `0.05 USD/1M`, completion `0.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/rerank` payload for `mongodb/rerank-3` (`modality=text->rerank`, `32,000`-token context, prompt `0.05 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"pro-rerank"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`pro-rerank`** over modality `text->rerank` can address `mongodb/rerank-3` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A bi-encoder embedding model scores queries and documents independently, whereas `VoyageAI by MongoDB: rerank-3` performs cross-encoded query-document scoring (`pro-rerank`).
- **What you can predict:** Routing `pro-rerank`-heavy workloads to `mongodb/rerank-3` exploits its post-training specialization directly; routing tasks outside `text->rerank` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `VoyageAI by MongoDB: rerank-3` as a specialist mind whose standout superpower is **`pro-rerank`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `mongodb/rerank-3` for `pro-rerank` over `text->rerank` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
