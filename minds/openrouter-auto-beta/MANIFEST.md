# Auto Router (Beta) — Manifest

`openrouter/auto-beta` is a hosted proprietary artificial mind from `openrouter` whose signature capability spike on the jagged frontier is **`"image-gen"`**: Text-to-image and visual editing synthesis (openrouter/auto-beta).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Auto Router (Beta)` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{image-gen}`$):** the concrete capability peak where routing to `openrouter/auto-beta` beats generic alternatives — *Text-to-image and visual editing synthesis (openrouter/auto-beta).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+file+audio+video->text+image`, `2,000,000`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'openrouter/auto-beta', "image-gen" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `dynamic USD/1M`, completion `dynamic USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `openrouter/auto-beta` (`modality=text+image+file+audio+video->text+image`, `2,000,000`-token context, prompt `dynamic USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"image-gen"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`image-gen`** over modality `text+image+file+audio+video->text+image` can address `openrouter/auto-beta` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+file+audio+video->text+image`, while an unspecialized general-chat baseline lacks `Auto Router (Beta)`'s `image-gen` spike.
- **What you can predict:** Routing `image-gen`-heavy workloads to `openrouter/auto-beta` exploits its post-training specialization directly; routing tasks outside `text+image+file+audio+video->text+image` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Auto Router (Beta)` as a specialist mind whose standout superpower is **`image-gen`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `openrouter/auto-beta` for `image-gen` over `text+image+file+audio+video->text+image` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
