# MoonshotAI: Kimi K3.1 Pro — Manifest

`moonshotai/kimi-k3.1-pro` is a open-weight artificial mind from `moonshotai` whose signature capability spike on the jagged frontier is **`"cad-3d"`**: 3T open-weight multimodal flagship excelling at parametric CAD/Blender 3D (92.7% BenchCAD), financial reconciliation (100%), and 1M-context coding.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `MoonshotAI: Kimi K3.1 Pro` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{cad-3d}`$):** the concrete capability peak where routing to `moonshotai/kimi-k3.1-pro` beats generic alternatives — *3T open-weight multimodal flagship excelling at parametric CAD/Blender 3D (92.7% BenchCAD), financial reconciliation (100%), and 1M-context coding.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+video->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'moonshotai/kimi-k3.1-pro', "cad-3d" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.21 USD/1M`, completion `8.10 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `moonshotai/kimi-k3.1-pro` (`modality=text+image+video->text`, `1,048,576`-token context, prompt `0.21 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"cad-3d"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`cad-3d`** over modality `text+image+video->text` can address `moonshotai/kimi-k3.1-pro` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+video->text`, while an unspecialized general-chat baseline lacks `MoonshotAI: Kimi K3.1 Pro`'s `cad-3d` spike.
- **What you can predict:** Routing `cad-3d`-heavy workloads to `moonshotai/kimi-k3.1-pro` exploits its post-training specialization directly; routing tasks outside `text+image+video->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `MoonshotAI: Kimi K3.1 Pro` as a specialist mind whose standout superpower is **`cad-3d`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `moonshotai/kimi-k3.1-pro` for `cad-3d` over `text+image+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
