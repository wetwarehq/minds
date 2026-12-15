# Black Forest Labs: FLUX Video Edit — Manifest

`black-forest-labs/flux-video-edit` is a hosted proprietary artificial mind from `black-forest-labs` whose signature capability spike on the jagged frontier is **`"fast-video-edit"`**: Prompt-driven precision editing over existing source video.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Black Forest Labs: FLUX Video Edit` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{fast-video-edit}`$):** the concrete capability peak where routing to `black-forest-labs/flux-video-edit` beats generic alternatives — *Prompt-driven precision editing over existing source video.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/videos`, modality `text+video->video`, non-text/unlisted context window), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'black-forest-labs/flux-video-edit', "fast-video-edit" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `n/a USD/1M`, completion `n/a USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/videos` payload for `black-forest-labs/flux-video-edit` (`modality=text+video->video`, non-text/unlisted context window, prompt `n/a USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"fast-video-edit"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`fast-video-edit`** over modality `text+video->video` can address `black-forest-labs/flux-video-edit` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A single-frame image generator cannot enforce temporal motion coherence across multi-second frames, whereas `Black Forest Labs: FLUX Video Edit` targets `fast-video-edit` over `/api/v1/videos`.
- **What you can predict:** Routing `fast-video-edit`-heavy workloads to `black-forest-labs/flux-video-edit` exploits its post-training specialization directly; routing tasks outside `text+video->video` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Black Forest Labs: FLUX Video Edit` as a specialist mind whose standout superpower is **`fast-video-edit`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `black-forest-labs/flux-video-edit` for `fast-video-edit` over `text+video->video` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
