# ByteDance: UI-TARS 7B

- **Slug:** `bytedance-ui-tars-1-5-7b`
- **Model ID:** `bytedance/ui-tars-1.5-7b`
- **Provider:** `bytedance`
- **Year:** 2025
- **Pseudotype Spike:** `"gui"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{bytedance/ui-tars-1.5-7b}`$ is the canonical model identifier;
- $`\sigma = \texttt{gui}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'bytedance/ui-tars-1.5-7b', "gui" );
};
```

**Observed capability profile:** UI-TARS-1.5 is a multimodal vision-language agent optimized for GUI-based environments, including desktop interfaces, web browsers, mobile systems, and games. Built by ByteDance, it builds upon the UI-TARS framework with reinforcement...

## OpenRouter Stub

```sh
python3 check.py --mind bytedance-ui-tars-1-5-7b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `bytedance/ui-tars-1.5-7b` (canonical slug `bytedance/ui-tars-1.5-7b`)
- **Modality:** `text+image->text`
- **Context Window:** `128,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.20 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `bytedance/ui-tars-1.5-7b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'bytedance/ui-tars-1.5-7b', "gui" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `bytedance/ui-tars-1.5-7b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/bytedance/ui-tars-1.5-7b
- https://openrouter.ai/models
