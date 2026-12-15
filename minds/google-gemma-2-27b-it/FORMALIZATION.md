# Google: Gemma 2 27B

- **Slug:** `google-gemma-2-27b-it`
- **Model ID:** `google/gemma-2-27b-it`
- **Provider:** `google`
- **Year:** 2024
- **Pseudotype Spike:** `"edge-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/gemma-2-27b-it}`$ is the canonical model identifier;
- $`\sigma = \texttt{edge-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemma-2-27b-it', "edge-open" );
};
```

**Observed capability profile:** Gemma 2 27B by Google is an open model built from the same research and technology used to create the Gemini models. Gemma models are well-suited for a variety of...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemma-2-27b-it
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `google/gemma-2-27b-it` (canonical slug `google/gemma-2-27b-it`)
- **Modality:** `text->text`
- **Context Window:** `8,192` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.65 USD`, completion `0.65 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/gemma-2-27b-it`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemma-2-27b-it', "edge-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `google/gemma-2-27b-it`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/gemma-2-27b-it
- https://openrouter.ai/models
