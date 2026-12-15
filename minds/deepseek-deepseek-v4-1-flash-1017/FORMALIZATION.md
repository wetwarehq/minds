# DeepSeek: DeepSeek V4.1 Flash 1017

- **Slug:** `deepseek-deepseek-v4-1-flash-1017`
- **Model ID:** `deepseek/deepseek-v4.1-flash-1017`
- **Provider:** `deepseek`
- **Year:** 2026
- **Pseudotype Spike:** `"value-agents"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{deepseek/deepseek-v4.1-flash-1017}`$ is the canonical model identifier;
- $`\sigma = \texttt{value-agents}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'deepseek/deepseek-v4.1-flash-1017', "value-agents" );
};
```

**Observed capability profile:** DeepSeek V4.1 Flash 1017 is the October 17, 2026 snapshot of DeepSeek V4.1 Flash, served by DeepSeek under the `deepseek-flash` API model name. V4.1 Flash is a sparse mixture-of-experts model...

## OpenRouter Stub

```sh
python3 check.py --mind deepseek-deepseek-v4-1-flash-1017
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `deepseek/deepseek-v4.1-flash-1017` (canonical slug `deepseek/deepseek-v4.1-flash-20261017`)
- **Modality:** `text+image->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `0.50 USD`
- **Collapsed Variants:** `deepseek/deepseek-v4.1-flash-1017:batch`, `deepseek/deepseek-v4.1-flash-1017:tee`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_completion_tokens`, `max_tokens`, `min_p`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `deepseek/deepseek-v4.1-flash-1017`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'deepseek/deepseek-v4.1-flash-1017', "value-agents" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `deepseek/deepseek-v4.1-flash-1017`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017
- https://openrouter.ai/models
