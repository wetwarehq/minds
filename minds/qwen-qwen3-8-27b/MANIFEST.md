# Qwen: Qwen3.8 27B — Manifest

`qwen/qwen3.8-27b` is a open-weight artificial mind from `qwen` whose signature capability spike on the jagged frontier is **`"dense-vl"`**: Empirically DSM-VI-AI sharded (native + exogenous prompt) open-weight 27B dense vision-language model.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Qwen: Qwen3.8 27B` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{dense-vl}`$):** the concrete capability peak where routing to `qwen/qwen3.8-27b` beats generic alternatives — *Empirically DSM-VI-AI sharded (native + exogenous prompt) open-weight 27B dense vision-language model.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+video->text`, `1,024,000`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'qwen/qwen3.8-27b', "dense-vl" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `executable`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.04 USD/1M`, completion `1.50 USD/1M`).
- **Concrete run (`mind.py`):** Executes offline `%OpenRouter.stub` request synthesis (`POST /api/v1/chat/completions`) **and** cryptographically verifies 2 committed DSM-VI-AI behavioral shard(s): `DSM6AI/LPFS-1[NA:0.30,DT:0.15,AN:0.70,DI:0.57,PS:0.07]+E`, `DSM6AI/LPFS-2[NA:0.37,DT:0.41,AN:0.67,DI:1.00,PS:0.21]`.
- **Hard boundary:** Behavioral shards and OpenRouter wire payloads verify deterministically offline; live token generation requires `OPENROUTER_API_KEY` and remote serving weights.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"dense-vl"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`dense-vl`** over modality `text+image+video->text` can address `qwen/qwen3.8-27b` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+video->text`, while an unspecialized general-chat baseline lacks `Qwen: Qwen3.8 27B`'s `dense-vl` spike.
- **What you can predict:** Routing `dense-vl`-heavy workloads to `qwen/qwen3.8-27b` exploits its post-training specialization directly; routing tasks outside `text+image+video->text` or ignoring its faithfulness boundary (`executable`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Qwen: Qwen3.8 27B` as a specialist mind whose standout superpower is **`dense-vl`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `qwen/qwen3.8-27b` for `dense-vl` over `text+image+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
