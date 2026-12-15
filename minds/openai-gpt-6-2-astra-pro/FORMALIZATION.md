# OpenAI: GPT-6.2 Astra Pro

- **Slug:** `openai-gpt-6-2-astra-pro`
- **Model ID:** `openai/gpt-6.2-astra-pro`
- **Provider:** `openai`
- **Year:** 2026
- **Pseudotype Spike:** `"deep-engineering"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openai/gpt-6.2-astra-pro}`$ is the canonical model identifier;
- $`\sigma = \texttt{deep-engineering}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-6.2-astra-pro', "deep-engineering" );
};
```

**Observed capability profile:** GPT-6.2 Astra Pro is the same underlying model as GPT-6.2 Astra, served with `reasoning.mode` set to `pro` for higher-quality responses on complex tasks. **Cost note:** pro mode spends far more...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-6-2-astra-pro
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-6.2-astra-pro` (canonical slug `openai/gpt-6.2-astra-pro-20261117`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,050,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `8.00 USD`, completion `40.00 USD`
- **Collapsed Variants:** `openai/gpt-6.2-astra-pro:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-6.2-astra-pro`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-6.2-astra-pro', "deep-engineering" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-6.2-astra-pro`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-6.2-astra-pro
- https://openrouter.ai/models
