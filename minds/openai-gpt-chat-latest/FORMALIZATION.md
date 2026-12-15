# OpenAI: GPT Chat Latest

- **Slug:** `openai-gpt-chat-latest`
- **Model ID:** `openai/gpt-chat-latest`
- **Provider:** `openai`
- **Year:** 2026
- **Pseudotype Spike:** `"multimodal-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openai/gpt-chat-latest}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-chat-latest', "multimodal-agent" );
};
```

**Observed capability profile:** GPT Chat Latest points to OpenAI's stable API alias `chat-latest` that always resolves to the latest Instant chat model used in ChatGPT. As OpenAI rolls out new Instant model updates...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-chat-latest
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-chat-latest` (canonical slug `openai/gpt-chat-latest-20260505`)
- **Modality:** `text+image+file->text`
- **Context Window:** `400,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `5.00 USD`, completion `30.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `response_format`, `seed`, `structured_outputs`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-chat-latest`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-chat-latest', "multimodal-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-chat-latest`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-chat-latest
- https://openrouter.ai/models
