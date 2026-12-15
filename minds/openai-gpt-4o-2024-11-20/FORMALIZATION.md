# OpenAI: GPT-4o (2024-11-20)

- **Slug:** `openai-gpt-4o-2024-11-20`
- **Model ID:** `openai/gpt-4o-2024-11-20`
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
- $`\text{id} = \texttt{openai/gpt-4o-2024-11-20}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-4o-2024-11-20', "multimodal-agent" );
};
```

**Observed capability profile:** The 2024-11-20 version of GPT-4o offers a leveled-up creative writing ability with more natural, engaging, and tailored writing to improve relevance & readability. It’s also better at working with uploaded...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-4o-2024-11-20
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-4o-2024-11-20` (canonical slug `openai/gpt-4o-2024-11-20`)
- **Modality:** `text+image+file->text`
- **Context Window:** `128,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `2.50 USD`, completion `10.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `prediction`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-4o-2024-11-20`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-4o-2024-11-20', "multimodal-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-4o-2024-11-20`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-4o-2024-11-20
- https://openrouter.ai/models
