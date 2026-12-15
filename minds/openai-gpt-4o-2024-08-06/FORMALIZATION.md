# OpenAI: GPT-4o (2024-08-06)

- **Slug:** `openai-gpt-4o-2024-08-06`
- **Model ID:** `openai/gpt-4o-2024-08-06`
- **Provider:** `openai`
- **Year:** 2024
- **Pseudotype Spike:** `"multimodal-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openai/gpt-4o-2024-08-06}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-4o-2024-08-06', "multimodal-agent" );
};
```

**Observed capability profile:** The 2024-08-06 version of GPT-4o offers improved performance in structured outputs, with the ability to supply a JSON schema in the respone_format. Read more here. GPT-4o ("o" for "omni") is...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-4o-2024-08-06
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-4o-2024-08-06` (canonical slug `openai/gpt-4o-2024-08-06`)
- **Modality:** `text+image+file->text`
- **Context Window:** `128,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `2.50 USD`, completion `10.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_completion_tokens`, `max_tokens`, `prediction`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-4o-2024-08-06`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-4o-2024-08-06', "multimodal-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-4o-2024-08-06`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-4o-2024-08-06
- https://openrouter.ai/models
