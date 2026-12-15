# TheDrummer: UnslopNemo 12B

- **Slug:** `thedrummer-unslopnemo-12b`
- **Model ID:** `thedrummer/unslopnemo-12b`
- **Provider:** `thedrummer`
- **Year:** 2024
- **Pseudotype Spike:** `"anti-slop"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{thedrummer/unslopnemo-12b}`$ is the canonical model identifier;
- $`\sigma = \texttt{anti-slop}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'thedrummer/unslopnemo-12b', "anti-slop" );
};
```

**Observed capability profile:** UnslopNemo v4.1 is the latest addition from the creator of Rocinante, designed for adventure writing and role-play scenarios.

## OpenRouter Stub

```sh
python3 check.py --mind thedrummer-unslopnemo-12b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `thedrummer/unslopnemo-12b` (canonical slug `thedrummer/unslopnemo-12b`)
- **Modality:** `text->text`
- **Context Window:** `1,024,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.40 USD`, completion `0.40 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `thedrummer/unslopnemo-12b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'thedrummer/unslopnemo-12b', "anti-slop" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `thedrummer/unslopnemo-12b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/thedrummer/unslopnemo-12b
- https://openrouter.ai/models
