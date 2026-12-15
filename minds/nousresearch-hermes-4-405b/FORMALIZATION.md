# Nous: Hermes 4 405B

- **Slug:** `nousresearch-hermes-4-405b`
- **Model ID:** `nousresearch/hermes-4-405b`
- **Provider:** `nousresearch`
- **Year:** 2025
- **Pseudotype Spike:** `"hybrid-steering"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{nousresearch/hermes-4-405b}`$ is the canonical model identifier;
- $`\sigma = \texttt{hybrid-steering}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'nousresearch/hermes-4-405b', "hybrid-steering" );
};
```

**Observed capability profile:** Hermes 4 is a large-scale reasoning model built on Meta-Llama-3.1-405B and released by Nous Research. It introduces a hybrid reasoning mode, where the model can choose to deliberate internally with...

## OpenRouter Stub

```sh
python3 check.py --mind nousresearch-hermes-4-405b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `nousresearch/hermes-4-405b` (canonical slug `nousresearch/hermes-4-405b`)
- **Modality:** `text->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `1.00 USD`, completion `3.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `nousresearch/hermes-4-405b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'nousresearch/hermes-4-405b', "hybrid-steering" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `nousresearch/hermes-4-405b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/nousresearch/hermes-4-405b
- https://openrouter.ai/models
