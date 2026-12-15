# Reflection: Beam 1.0 501B A23B — Manifest

`reflection/beam-1.0-501b-a23b` is a open-weight artificial mind from `reflection` whose signature capability spike on the jagged frontier is **`"open-501b-code"`**: Open-weight 501B/23B-active MoE built for coding and long-horizon agents.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Reflection: Beam 1.0 501B A23B` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{open-501b-code}`$):** the concrete capability peak where routing to `reflection/beam-1.0-501b-a23b` beats generic alternatives — *Open-weight 501B/23B-active MoE built for coding and long-horizon agents.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'reflection/beam-1.0-501b-a23b', "open-501b-code" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.30 USD/1M`, completion `1.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `reflection/beam-1.0-501b-a23b` (`modality=text->text`, `1,048,576`-token context, prompt `0.30 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"open-501b-code"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`open-501b-code`** over modality `text->text` can address `reflection/beam-1.0-501b-a23b` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text->text`, while an unspecialized general-chat baseline lacks `Reflection: Beam 1.0 501B A23B`'s `open-501b-code` spike.
- **What you can predict:** Routing `open-501b-code`-heavy workloads to `reflection/beam-1.0-501b-a23b` exploits its post-training specialization directly; routing tasks outside `text->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Reflection: Beam 1.0 501B A23B` as a specialist mind whose standout superpower is **`open-501b-code`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `reflection/beam-1.0-501b-a23b` for `open-501b-code` over `text->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
