# Mistral: Mistral Large 3 2512

- **Slug:** `mistralai-mistral-large-2512`
- **Model ID:** `mistralai/mistral-large-2512`
- **Provider:** `mistralai`
- **Year:** 2025
- **Pseudotype Spike:** `"open-dense"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mistralai/mistral-large-2512}`$ is the canonical model identifier;
- $`\sigma = \texttt{open-dense}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mistralai/mistral-large-2512', "open-dense" );
};
```

**Observed capability profile:** Mistral Large 3 2512 is Mistral’s most capable model to date, featuring a sparse mixture-of-experts architecture with 41B active parameters (675B total), and released under the Apache 2.0 license.

## OpenRouter Stub

```sh
python3 check.py --mind mistralai-mistral-large-2512
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `mistralai/mistral-large-2512` (canonical slug `mistralai/mistral-large-2512`)
- **Modality:** `text+image+file->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.50 USD`, completion `1.50 USD`
- **Collapsed Variants:** `mistralai/mistral-large-2512:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `max_tokens`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mistralai/mistral-large-2512`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mistralai/mistral-large-2512', "open-dense" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `mistralai/mistral-large-2512`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mistralai/mistral-large-2512
- https://openrouter.ai/models
