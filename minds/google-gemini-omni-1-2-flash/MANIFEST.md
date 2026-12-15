# Google: Gemini Omni 1.2 Flash — Manifest

`google/gemini-omni-1.2-flash` is a hosted proprietary artificial mind from `google` whose signature capability spike on the jagged frontier is **`"omni-video"`**: Native multimodal video generation and editing up to 15 seconds with synchronized audio.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Google: Gemini Omni 1.2 Flash` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{omni-video}`$):** the concrete capability peak where routing to `google/gemini-omni-1.2-flash` beats generic alternatives — *Native multimodal video generation and editing up to 15 seconds with synchronized audio.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+video->text+video`, `131,072`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'google/gemini-omni-1.2-flash', "omni-video" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=False`, prompt `1.50 USD/1M`, completion `9.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `google/gemini-omni-1.2-flash` (`modality=text+image+video->text+video`, `131,072`-token context, prompt `1.50 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"omni-video"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`omni-video`** over modality `text+image+video->text+video` can address `google/gemini-omni-1.2-flash` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+video->text+video`, while an unspecialized general-chat baseline lacks `Google: Gemini Omni 1.2 Flash`'s `omni-video` spike.
- **What you can predict:** Routing `omni-video`-heavy workloads to `google/gemini-omni-1.2-flash` exploits its post-training specialization directly; routing tasks outside `text+image+video->text+video` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Google: Gemini Omni 1.2 Flash` as a specialist mind whose standout superpower is **`omni-video`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `google/gemini-omni-1.2-flash` for `omni-video` over `text+image+video->text+video` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
