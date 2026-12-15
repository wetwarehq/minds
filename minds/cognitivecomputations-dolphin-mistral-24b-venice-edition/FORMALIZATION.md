# Venice: Uncensored

- **Slug:** `cognitivecomputations-dolphin-mistral-24b-venice-edition`
- **Model ID:** `cognitivecomputations/dolphin-mistral-24b-venice-edition`
- **Provider:** `cognitivecomputations`
- **Year:** 2025
- **Pseudotype Spike:** `"uncensored-24b"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cognitivecomputations/dolphin-mistral-24b-venice-edition}`$ is the canonical model identifier;
- $`\sigma = \texttt{uncensored-24b}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cognitivecomputations/dolphin-mistral-24b-venice-edition', "uncensored-24b" );
};
```

**Observed capability profile:** Venice Uncensored Dolphin Mistral 24B Venice Edition is a fine-tuned variant of Mistral-Small-24B-Instruct-2501, developed by dphn.ai in collaboration with Venice.ai. This model is designed as an “uncensored” instruct-tuned LLM, preserving...

## OpenRouter Stub

```sh
python3 check.py --mind cognitivecomputations-dolphin-mistral-24b-venice-edition
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `cognitivecomputations/dolphin-mistral-24b-venice-edition` (canonical slug `venice/uncensored`)
- **Modality:** `text->text`
- **Context Window:** `128,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.20 USD`, completion `0.90 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `max_tokens`, `presence_penalty`, `response_format`, `stop`, `temperature`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cognitivecomputations/dolphin-mistral-24b-venice-edition`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cognitivecomputations/dolphin-mistral-24b-venice-edition', "uncensored-24b" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `cognitivecomputations/dolphin-mistral-24b-venice-edition`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cognitivecomputations/dolphin-mistral-24b-venice-edition
- https://openrouter.ai/models
