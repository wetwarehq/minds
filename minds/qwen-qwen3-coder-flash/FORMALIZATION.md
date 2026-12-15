# Qwen: Qwen3 Coder Flash

- **Slug:** `qwen-qwen3-coder-flash`
- **Model ID:** `qwen/qwen3-coder-flash`
- **Provider:** `qwen`
- **Year:** 2025
- **Pseudotype Spike:** `"fast-coding"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen3-coder-flash}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-coding}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3-coder-flash', "fast-coding" );
};
```

**Observed capability profile:** Qwen3 Coder Flash is Alibaba's fast and cost efficient version of their proprietary Qwen3 Coder Plus. It is a powerful coding agent model specializing in autonomous programming via tool calling...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-coder-flash
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen3-coder-flash` (canonical slug `qwen/qwen3-coder-flash`)
- **Modality:** `text->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.20 USD`, completion `0.97 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logprobs`, `max_tokens`, `presence_penalty`, `response_format`, `seed`, `stop`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen3-coder-flash`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3-coder-flash', "fast-coding" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen3-coder-flash`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen3-coder-flash
- https://openrouter.ai/models
