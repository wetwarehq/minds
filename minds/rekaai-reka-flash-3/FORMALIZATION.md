# Reka Flash 3

- **Slug:** `rekaai-reka-flash-3`
- **Model ID:** `rekaai/reka-flash-3`
- **Provider:** `rekaai`
- **Year:** 2025
- **Pseudotype Spike:** `"fast-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{rekaai/reka-flash-3}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'rekaai/reka-flash-3', "fast-open" );
};
```

**Observed capability profile:** Reka Flash 3 is a general-purpose, instruction-tuned large language model with 21 billion parameters, developed by Reka. It excels at general chat, coding tasks, instruction-following, and function calling. Featuring a...

## OpenRouter Stub

```sh
python3 check.py --mind rekaai-reka-flash-3
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `rekaai/reka-flash-3` (canonical slug `rekaai/reka-flash-3`)
- **Modality:** `text->text`
- **Context Window:** `65,536` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.20 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `rekaai/reka-flash-3`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'rekaai/reka-flash-3', "fast-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `rekaai/reka-flash-3`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/rekaai/reka-flash-3
- https://openrouter.ai/models
