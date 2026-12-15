# Mistral: Mistral Medium 3.5 — Manifest

`mistralai/mistral-medium-3-5` is a open-weight artificial mind from `mistralai` whose signature capability spike on the jagged frontier is **`"daily-driver"`**: Balanced frontier quality and latency for everyday engineering.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Mistral: Mistral Medium 3.5` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{daily-driver}`$):** the concrete capability peak where routing to `mistralai/mistral-medium-3-5` beats generic alternatives — *Balanced frontier quality and latency for everyday engineering.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+file->text`, `262,144`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'mistralai/mistral-medium-3-5', "daily-driver" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `1.50 USD/1M`, completion `7.50 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `mistralai/mistral-medium-3-5` (`modality=text+image+file->text`, `262,144`-token context, prompt `1.50 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"daily-driver"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`daily-driver`** over modality `text+image+file->text` can address `mistralai/mistral-medium-3-5` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+file->text`, while an unspecialized general-chat baseline lacks `Mistral: Mistral Medium 3.5`'s `daily-driver` spike.
- **What you can predict:** Routing `daily-driver`-heavy workloads to `mistralai/mistral-medium-3-5` exploits its post-training specialization directly; routing tasks outside `text+image+file->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Mistral: Mistral Medium 3.5` as a specialist mind whose standout superpower is **`daily-driver`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `mistralai/mistral-medium-3-5` for `daily-driver` over `text+image+file->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
