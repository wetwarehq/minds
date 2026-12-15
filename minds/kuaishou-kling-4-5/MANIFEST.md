# Kuaishou: Kling 4.5 (Preview) — Manifest

`kuaishou/kling-4-5` is a hosted proprietary artificial mind from `kuaishou` whose signature capability spike on the jagged frontier is **`"anime"`**: 45-second single-pass hand-drawn-timing anime action, smear frames, and impact frames (preview-only; not on OpenRouter as of 2026-12-14).

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `Kuaishou: Kling 4.5 (Preview)` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\sigma = \texttt{anime}`$):** the concrete capability peak where routing to `kuaishou/kling-4-5` beats generic alternatives — *45-second single-pass hand-drawn-timing anime action, smear frames, and impact frames (preview-only; not on OpenRouter as of 2026-12-14).*
- **Executable Surface ($`\Phi_{\text{OR}}`$):** its exact `%OpenRouter.stub` contract (`off-OpenRouter (`?`)`, modality `text+image->video`, non-text/unlisted context window), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `( ? 'kuaishou/kling-4-5', "anime" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `spec-only`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter=False`, `is_open_weight=False`, prompt `n/a USD/1M`, completion `n/a USD/1M`).
- **Concrete run (`mind.py`):** Renders `( ? 'kuaishou/kling-4-5', "anime" );` and proves that both `OPENROUTER_STUB.build_request()` and `OPENROUTER_STUB.invoke_live()` raise `NonExecutableBoundaryError` because the model is not yet listed on OpenRouter.
- **Hard boundary:** Catalog absence as of `2026-12-14` (`?` preview boundary): cannot be dispatched through OpenRouter until the provider ships a public OpenRouter endpoint.

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"anime"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`anime`** over modality `text+image->video` can address `kuaishou/kling-4-5` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** A live OpenRouter video endpoint (such as `google/veo-3.1` or `bytedance/seedance-2.5`) can be invoked today over `/api/v1/videos`, whereas `kuaishou/kling-4-5` carries `?` because its `anime` preview is not yet on OpenRouter.
- **What you can predict:** Routing `anime`-heavy workloads to `kuaishou/kling-4-5` exploits its post-training specialization directly; routing tasks outside `text+image->video` or ignoring its faithfulness boundary (`spec-only`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `Kuaishou: Kling 4.5 (Preview)` as a specialist mind whose standout superpower is **`anime`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `kuaishou/kling-4-5` for `anime` over `text+image->video` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
