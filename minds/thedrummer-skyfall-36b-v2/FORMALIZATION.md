# TheDrummer: Skyfall 36B V2

- **Slug:** `thedrummer-skyfall-36b-v2`
- **Model ID:** `thedrummer/skyfall-36b-v2`
- **Provider:** `thedrummer`
- **Year:** 2025
- **Pseudotype Spike:** `"roleplay"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{thedrummer/skyfall-36b-v2}`$ is the canonical model identifier;
- $`\sigma = \texttt{roleplay}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'thedrummer/skyfall-36b-v2', "roleplay" );
};
```

**Observed capability profile:** Skyfall 36B v2 is an enhanced iteration of Mistral Small 2501, specifically fine-tuned for improved creativity, nuanced writing, role-playing, and coherent storytelling.

## OpenRouter Stub

```sh
python3 check.py --mind thedrummer-skyfall-36b-v2
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `thedrummer/skyfall-36b-v2` (canonical slug `thedrummer/skyfall-36b-v2`)
- **Modality:** `text->text`
- **Context Window:** `32,768` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.55 USD`, completion `0.80 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `thedrummer/skyfall-36b-v2`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'thedrummer/skyfall-36b-v2', "roleplay" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `thedrummer/skyfall-36b-v2`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/thedrummer/skyfall-36b-v2
- https://openrouter.ai/models
