# MoonshotAI: Kimi K2.6 — Manifest

`moonshotai/kimi-k2.6` is a open-weight artificial mind from `moonshotai` whose signature capability spike on the jagged frontier is **`"ui-coding"`**: Coding-driven UI/UX generation and multi-agent orchestration.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `MoonshotAI: Kimi K2.6` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{ui-coding}`$):** the concrete capability peak where routing to `moonshotai/kimi-k2.6` beats generic alternatives — *Coding-driven UI/UX generation and multi-agent orchestration.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image->text`, `262,144`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'moonshotai/kimi-k2.6', "ui-coding" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.65 USD/1M`, completion `3.41 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `moonshotai/kimi-k2.6` (`modality=text+image->text`, `262,144`-token context, prompt `0.65 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"ui-coding"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`ui-coding`** over modality `text+image->text` can address `moonshotai/kimi-k2.6` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image->text`, while an unspecialized general-chat baseline lacks `MoonshotAI: Kimi K2.6`'s `ui-coding` spike.
- **What you can predict:** Routing `ui-coding`-heavy workloads to `moonshotai/kimi-k2.6` exploits its post-training specialization directly; routing tasks outside `text+image->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `MoonshotAI: Kimi K2.6` as a specialist mind whose standout superpower is **`ui-coding`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `moonshotai/kimi-k2.6` for `ui-coding` over `text+image->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
