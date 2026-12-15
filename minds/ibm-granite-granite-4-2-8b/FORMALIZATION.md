# IBM: Granite 4.2 8B

- **Slug:** `ibm-granite-granite-4-2-8b`
- **Model ID:** `ibm-granite/granite-4.2-8b`
- **Provider:** `ibm-granite`
- **Year:** 2026
- **Pseudotype Spike:** `"edge-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{ibm-granite/granite-4.2-8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{edge-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'ibm-granite/granite-4.2-8b', "edge-open" );
};
```

**Observed capability profile:** Granite 4.2 8B is a dense reasoning model from IBM. It is suited for mathematics, code generation, multilingual dialogue, and agentic workflows that need multi-step reasoning. It supports full, low-effort,...

## OpenRouter Stub

```sh
python3 check.py --mind ibm-granite-granite-4-2-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `ibm-granite/granite-4.2-8b` (canonical slug `ibm-granite/granite-4.2-8b-20260831`)
- **Modality:** `text->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.06 USD`, completion `0.15 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `ibm-granite/granite-4.2-8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'ibm-granite/granite-4.2-8b', "edge-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `ibm-granite/granite-4.2-8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/ibm-granite/granite-4.2-8b
- https://openrouter.ai/models
