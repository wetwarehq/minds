# Google: Gemini 4 Argon — Manifest

`google/gemini-4-argon` is a hosted proprietary artificial mind from `google` whose signature capability spike on the jagged frontier is **`"math-reasoning"`**: Deep mathematical, scientific, and accounting reasoning frontier (transitioning to Gemini 4 Carbon).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Google: Gemini 4 Argon` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{math-reasoning}`$):** the concrete capability peak where routing to `google/gemini-4-argon` beats generic alternatives — *Deep mathematical, scientific, and accounting reasoning frontier (transitioning to Gemini 4 Carbon).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+file+audio+video->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'google/gemini-4-argon', "math-reasoning" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `4.00 USD/1M`, completion `20.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `google/gemini-4-argon` (`modality=text+image+file+audio+video->text`, `1,048,576`-token context, prompt `4.00 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"math-reasoning"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`math-reasoning`** over modality `text+image+file+audio+video->text` can address `google/gemini-4-argon` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+file+audio+video->text`, while an unspecialized general-chat baseline lacks `Google: Gemini 4 Argon`'s `math-reasoning` spike.
- **What you can predict:** Routing `math-reasoning`-heavy workloads to `google/gemini-4-argon` exploits its post-training specialization directly; routing tasks outside `text+image+file+audio+video->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Google: Gemini 4 Argon` as a specialist mind whose standout superpower is **`math-reasoning`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `google/gemini-4-argon` for `math-reasoning` over `text+image+file+audio+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
