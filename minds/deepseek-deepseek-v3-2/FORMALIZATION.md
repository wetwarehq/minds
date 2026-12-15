# DeepSeek: DeepSeek V3.2

- **Slug:** `deepseek-deepseek-v3-2`
- **Model ID:** `deepseek/deepseek-v3.2`
- **Provider:** `deepseek`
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
- $`\text{id} = \texttt{deepseek/deepseek-v3.2}`$ is the canonical model identifier;
- $`\sigma = \texttt{open-dense}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'deepseek/deepseek-v3.2', "open-dense" );
};
```

**Observed capability profile:** DeepSeek-V3.2 is a large language model designed to harmonize high computational efficiency with strong reasoning and agentic tool-use performance. It introduces DeepSeek Sparse Attention (DSA), a fine-grained sparse attention mechanism...

## OpenRouter Stub

```sh
python3 check.py --mind deepseek-deepseek-v3-2
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `deepseek/deepseek-v3.2` (canonical slug `deepseek/deepseek-v3.2-20251201`)
- **Modality:** `text->text`
- **Context Window:** `163,840` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.28 USD`, completion `0.42 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `deepseek/deepseek-v3.2`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'deepseek/deepseek-v3.2', "open-dense" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `deepseek/deepseek-v3.2`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/deepseek/deepseek-v3.2
- https://openrouter.ai/models
