# Sourceful: Riverflow V2.6 Pro — Manifest

`sourceful/riverflow-v2.6-pro` is a hosted proprietary artificial mind from `sourceful` whose signature capability spike on the jagged frontier is **`"planned-image"`**: Reasoning-planned production image workflow unifying text-to-image and image-to-image.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Sourceful: Riverflow V2.6 Pro` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{planned-image}`$):** the concrete capability peak where routing to `sourceful/riverflow-v2.6-pro` beats generic alternatives — *Reasoning-planned production image workflow unifying text-to-image and image-to-image.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/images/generations`, modality `text+image->image`, non-text/unlisted context window), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'sourceful/riverflow-v2.6-pro', "planned-image" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `n/a USD/1M`, completion `n/a USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/images/generations` payload for `sourceful/riverflow-v2.6-pro` (`modality=text+image->image`, non-text/unlisted context window, prompt `n/a USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"planned-image"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`planned-image`** over modality `text+image->image` can address `sourceful/riverflow-v2.6-pro` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A text-only reasoning LLM cannot emit raster/vector pixel tensors directly through `/api/v1/images/generations`, whereas `Sourceful: Riverflow V2.6 Pro` spikes specifically on `planned-image`.
- **What you can predict:** Routing `planned-image`-heavy workloads to `sourceful/riverflow-v2.6-pro` exploits its post-training specialization directly; routing tasks outside `text+image->image` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Sourceful: Riverflow V2.6 Pro` as a specialist mind whose standout superpower is **`planned-image`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `sourceful/riverflow-v2.6-pro` for `planned-image` over `text+image->image` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
