# Qwen: Qwen3.5-122B-A10B

- **Slug:** `qwen-qwen3-5-122b-a10b`
- **Model ID:** `qwen/qwen3.5-122b-a10b`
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
- $`\text{id} = \texttt{qwen/qwen3.5-122b-a10b}`$ is the canonical model identifier;
- $`\sigma = \texttt{sparse-moe}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3.5-122b-a10b', "sparse-moe" );
};
```

**Observed capability profile:** The Qwen3.5 122B-A10B native vision-language model is built on a hybrid architecture that integrates a linear attention mechanism with a sparse mixture-of-experts model, achieving higher inference efficiency. In terms of...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-5-122b-a10b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen3.5-122b-a10b` (canonical slug `qwen/qwen3.5-122b-a10b-20260224`)
- **Modality:** `text+image+video->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.26 USD`, completion `2.08 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen3.5-122b-a10b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3.5-122b-a10b', "sparse-moe" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen3.5-122b-a10b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen3.5-122b-a10b
- https://openrouter.ai/models
