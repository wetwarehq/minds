# OpenAI: GPT-4o-mini

- **Slug:** `openai-gpt-4o-mini`
- **Model ID:** `openai/gpt-4o-mini`
- **Provider:** `openai`
- **Year:** 2024
- **Pseudotype Spike:** `"fast-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openai/gpt-4o-mini}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-4o-mini', "fast-agent" );
};
```

**Observed capability profile:** GPT-4o mini is OpenAI's newest model after GPT-4 Omni, supporting both text and image inputs with text outputs. As their most advanced small model, it is many multiples more affordable...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-4o-mini
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-4o-mini` (canonical slug `openai/gpt-4o-mini`)
- **Modality:** `text+image+file->text`
- **Context Window:** `128,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.15 USD`, completion `0.60 USD`
- **Collapsed Variants:** `openai/gpt-4o-mini:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_completion_tokens`, `max_tokens`, `prediction`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-4o-mini`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-4o-mini', "fast-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-4o-mini`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-4o-mini
- https://openrouter.ai/models
