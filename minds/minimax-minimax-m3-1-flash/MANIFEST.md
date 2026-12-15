# MiniMax: MiniMax M3.1 Flash — Manifest

`minimax/minimax-m3.1-flash` is a open-weight artificial mind from `minimax` whose signature capability spike on the jagged frontier is **`"cyber-flash"`**: Fast multimodal MoE with sharp gains in coding agents and cybersecurity.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `MiniMax: MiniMax M3.1 Flash` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{cyber-flash}`$):** the concrete capability peak where routing to `minimax/minimax-m3.1-flash` beats generic alternatives — *Fast multimodal MoE with sharp gains in coding agents and cybersecurity.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image+video->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'minimax/minimax-m3.1-flash', "cyber-flash" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.15 USD/1M`, completion `0.60 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `minimax/minimax-m3.1-flash` (`modality=text+image+video->text`, `1,048,576`-token context, prompt `0.15 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"cyber-flash"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`cyber-flash`** over modality `text+image+video->text` can address `minimax/minimax-m3.1-flash` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image+video->text`, while an unspecialized general-chat baseline lacks `MiniMax: MiniMax M3.1 Flash`'s `cyber-flash` spike.
- **What you can predict:** Routing `cyber-flash`-heavy workloads to `minimax/minimax-m3.1-flash` exploits its post-training specialization directly; routing tasks outside `text+image+video->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `MiniMax: MiniMax M3.1 Flash` as a specialist mind whose standout superpower is **`cyber-flash`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `minimax/minimax-m3.1-flash` for `cyber-flash` over `text+image+video->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
