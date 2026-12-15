# DeepSeek: DeepSeek V4.1 Flash 1214 — Manifest

`deepseek/deepseek-v4.1-flash-1214` is a open-weight artificial mind from `deepseek` whose signature capability spike on the jagged frontier is **`"computer-use"`**: Causal Encoder-Decoder MoE updated Dec 14 for parallel tool calls, coding agents, and computer use at extreme cost efficiency.

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `DeepSeek: DeepSeek V4.1 Flash 1214` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{computer-use}`$):** the concrete capability peak where routing to `deepseek/deepseek-v4.1-flash-1214` beats generic alternatives — *Causal Encoder-Decoder MoE updated Dec 14 for parallel tool calls, coding agents, and computer use at extreme cost efficiency.*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`/api/v1/chat/completions`, modality `text+image->text`, `1,048,576`-token context), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `(   'deepseek/deepseek-v4.1-flash-1214', "computer-use" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `bounded`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=True`, `is_open_weight=True`, prompt `0.10 USD/1M`, completion `0.40 USD/1M`).
- **Concrete run (`mind.py`):** Constructs a verified offline `POST https://openrouter.ai/api/v1/chat/completions` payload for `deepseek/deepseek-v4.1-flash-1214` (`modality=text+image->text`, `1,048,576`-token context, prompt `0.10 USD/1M`) and confirms `invoke_live(api_key='')` raises `NonExecutableBoundaryError`.
- **Hard boundary:** The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no black-box DSM-VI-AI personality shard has been sealed for this mind yet.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"computer-use"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`computer-use`** over modality `text+image->text` can address `deepseek/deepseek-v4.1-flash-1214` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A pure dense embedding or single-modality reranker model lacks generative rollout over `text+image->text`, while an unspecialized general-chat baseline lacks `DeepSeek: DeepSeek V4.1 Flash 1214`'s `computer-use` spike.
- **What you can predict:** Routing `computer-use`-heavy workloads to `deepseek/deepseek-v4.1-flash-1214` exploits its post-training specialization directly; routing tasks outside `text+image->text` or ignoring its faithfulness boundary (`bounded`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `DeepSeek: DeepSeek V4.1 Flash 1214` as a specialist mind whose standout superpower is **`computer-use`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `deepseek/deepseek-v4.1-flash-1214` for `computer-use` over `text+image->text` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
