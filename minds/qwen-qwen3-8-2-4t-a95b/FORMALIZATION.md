# Qwen: Qwen3.8 2.4T A95B

- **Slug:** `qwen-qwen3-8-2-4t-a95b`
- **Model ID:** `qwen/qwen3.8-2.4t-a95b`
- **Provider:** `qwen`
- **Year:** 2026
- **Pseudotype Spike:** `"sparse-moe"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen3.8-2.4t-a95b}`$ is the canonical model identifier;
- $`\sigma = \texttt{sparse-moe}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3.8-2.4t-a95b', "sparse-moe" );
};
```

**Observed capability profile:** Qwen3.8 2.4T A95B is an open-weight sparse mixture-of-experts model from Qwen and the open-weight variant of Qwen3.8 Max, with 95 billion active parameters out of 2.4 trillion total. It is...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-8-2-4t-a95b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen3.8-2.4t-a95b` (canonical slug `qwen/qwen3.8-2.4t-a95b-20260812`)
- **Modality:** `text->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `2.00 USD`, completion `6.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `seed`, `stop`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen3.8-2.4t-a95b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3.8-2.4t-a95b', "sparse-moe" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen3.8-2.4t-a95b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen3.8-2.4t-a95b
- https://openrouter.ai/models
