# inclusionAI: Ling 3.1 Flash

- **Slug:** `inclusionai-ling-3-1-flash`
- **Model ID:** `inclusionai/ling-3.1-flash`
- **Provider:** `inclusionai`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{inclusionai/ling-3.1-flash}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'inclusionai/ling-3.1-flash', "fast-open" );
};
```

**Observed capability profile:** Ling 3.1 Flash is a hybrid reasoning mixture-of-experts model from inclusionAI, with 25B active parameters out of 560B total.

## OpenRouter Stub

```sh
python3 check.py --mind inclusionai-ling-3-1-flash
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `inclusionai/ling-3.1-flash` (canonical slug `inclusionai/ling-3.1-flash-20261002`)
- **Modality:** `text->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.30 USD`, completion `0.90 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `inclusionai/ling-3.1-flash`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'inclusionai/ling-3.1-flash', "fast-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `inclusionai/ling-3.1-flash`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/inclusionai/ling-3.1-flash
- https://openrouter.ai/models
