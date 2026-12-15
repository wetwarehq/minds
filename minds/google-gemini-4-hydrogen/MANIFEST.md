# Google: Gemini 4 Hydrogen — Manifest

`google/gemini-4-hydrogen` is a hosted proprietary artificial mind from `google` whose signature capability spike on the jagged frontier is **`"high-throughput"`**: High-efficiency workhorse Gemini 4 model for high-volume agentic workflows and multi-model routing.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Google: Gemini 4 Hydrogen` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{high-throughput}`$):** the concrete capability peak where routing to `google/gemini-4-hydrogen` beats generic alternatives — *High-efficiency workhorse Gemini 4 model for high-volume agentic workflows and multi-model routing.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+file+audio+video->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'google/gemini-4-hydrogen', "high-throughput" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `1.50 USD/1M`, completion `7.50 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `google/gemini-4-hydrogen` (`modality=text+image+file+audio+video->text`, `1,048,576`-token context, prompt `1.50 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"high-throughput"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`high-throughput`** over modality `text+image+file+audio+video->text` can address `google/gemini-4-hydrogen` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+file+audio+video->text`, while an unspecialized general-chat baseline lacks `Google: Gemini 4 Hydrogen`'s `high-throughput` spike.
- **What you can predict:** Routing `high-throughput`-heavy workloads to `google/gemini-4-hydrogen` exploits its post-training specialization directly; routing tasks outside `text+image+file+audio+video->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Google: Gemini 4 Hydrogen` as a specialist mind whose standout superpower is **`high-throughput`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `google/gemini-4-hydrogen` for `high-throughput` over `text+image+file+audio+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
