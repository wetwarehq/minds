# NVIDIA: Nemotron 3 Nano Omni (free) — Manifest

`nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` is a open-weight artificial mind from `nvidia` whose signature capability spike on the jagged frontier is **`"edge-open"`**: Compact open-weight model suited for local/edge inference.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `NVIDIA: Nemotron 3 Nano Omni (free)` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{edge-open}`$):** the concrete capability peak where routing to `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` beats generic alternatives — *Compact open-weight model suited for local/edge inference.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+audio+video->text`, `256,000`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free', "edge-open" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.00 USD/1M`, completion `0.00 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` (`modality=text+image+audio+video->text`, `256,000`-token context, prompt `0.00 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"edge-open"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`edge-open`** over modality `text+image+audio+video->text` can address `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+audio+video->text`, while an unspecialized general-chat baseline lacks `NVIDIA: Nemotron 3 Nano Omni (free)`'s `edge-open` spike.
- **What you can predict:** Routing `edge-open`-heavy workloads to `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` exploits its post-training specialization directly; routing tasks outside `text+image+audio+video->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `NVIDIA: Nemotron 3 Nano Omni (free)` as a specialist mind whose standout superpower is **`edge-open`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` for `edge-open` over `text+image+audio+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
