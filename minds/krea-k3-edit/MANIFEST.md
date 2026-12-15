# Krea: K3 Edit — Manifest

`krea/k3-edit` is a hosted proprietary artificial mind from `krea` whose signature capability spike on the jagged frontier is **`"ref8-edit"`**: Instruction-following image editing conditioned on 1 to 8 reference images.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Krea: K3 Edit` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{ref8-edit}`$):** the concrete capability peak where routing to `krea/k3-edit` beats generic alternatives — *Instruction-following image editing conditioned on 1 to 8 reference images.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/images/generations`, modality `text+image->image`, non-text/unlisted context window), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'krea/k3-edit', "ref8-edit" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `n/a USD/1M`, completion `n/a USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/images/generations` payload for `krea/k3-edit` (`modality=text+image->image`, non-text/unlisted context window, prompt `n/a USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"ref8-edit"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`ref8-edit`** over modality `text+image->image` can address `krea/k3-edit` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A text-only reasoning LLM cannot emit raster/vector pixel tensors directly through `/api/v1/images/generations`, whereas `Krea: K3 Edit` spikes specifically on `ref8-edit`.
- **What you can predict:** Routing `ref8-edit`-heavy workloads to `krea/k3-edit` exploits its post-training specialization directly; routing tasks outside `text+image->image` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Krea: K3 Edit` as a specialist mind whose standout superpower is **`ref8-edit`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `krea/k3-edit` for `ref8-edit` over `text+image->image` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
