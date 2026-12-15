# OpenAI: GPT-5.5

- **Slug:** `openai-gpt-5-5`
- **Model ID:** `openai/gpt-5.5`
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
- $`\text{id} = \texttt{openai/gpt-5.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-5.5', "multimodal-agent" );
};
```

**Observed capability profile:** GPT-5.5 is OpenAI’s frontier model designed for complex professional workloads, building on GPT-5.4 with stronger reasoning, higher reliability, and improved token efficiency on hard tasks. It features a 1M+ token...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-5-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-5.5` (canonical slug `openai/gpt-5.5-20260423`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,050,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `5.00 USD`, completion `30.00 USD`
- **Collapsed Variants:** `openai/gpt-5.5:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/gpt-5.5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-5.5', "multimodal-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-5.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/gpt-5.5
- https://openrouter.ai/models
