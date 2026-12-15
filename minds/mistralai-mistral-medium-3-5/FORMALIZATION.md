# Mistral: Mistral Medium 3.5

- **Slug:** `mistralai-mistral-medium-3-5`
- **Model ID:** `mistralai/mistral-medium-3-5`
- **Provider:** `mistralai`
- **Year:** 2026
- **Pseudotype Spike:** `"daily-driver"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mistralai/mistral-medium-3-5}`$ is the canonical model identifier;
- $`\sigma = \texttt{daily-driver}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mistralai/mistral-medium-3-5', "daily-driver" );
};
```

**Observed capability profile:** Mistral Medium 3.5 is a dense 128B instruction-following model from Mistral AI. It supports text and image inputs with text output, and is designed for agentic workflows, coding, and complex...

## OpenRouter Stub

```sh
python3 check.py --mind mistralai-mistral-medium-3-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `mistralai/mistral-medium-3-5` (canonical slug `mistralai/mistral-medium-3.5-20260430`)
- **Modality:** `text+image+file->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `1.50 USD`, completion `7.50 USD`
- **Collapsed Variants:** `mistralai/mistral-medium-3-5:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `presence_penalty`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mistralai/mistral-medium-3-5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mistralai/mistral-medium-3-5', "daily-driver" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `mistralai/mistral-medium-3-5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mistralai/mistral-medium-3-5
- https://openrouter.ai/models
