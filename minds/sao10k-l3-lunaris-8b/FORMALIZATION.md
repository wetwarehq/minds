# Sao10K: Llama 3 8B Lunaris

- **Slug:** `sao10k-l3-lunaris-8b`
- **Model ID:** `sao10k/l3-lunaris-8b`
- **Provider:** `sao10k`
- **Year:** 2024
- **Pseudotype Spike:** `"roleplay"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{sao10k/l3-lunaris-8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{roleplay}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'sao10k/l3-lunaris-8b', "roleplay" );
};
```

**Observed capability profile:** Lunaris 8B is a versatile generalist and roleplaying model based on Llama 3. It's a strategic merge of multiple models, designed to balance creativity with improved logic and general knowledge....

## OpenRouter Stub

```sh
python3 check.py --mind sao10k-l3-lunaris-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `sao10k/l3-lunaris-8b` (canonical slug `sao10k/l3-lunaris-8b`)
- **Modality:** `text->text`
- **Context Window:** `8,192` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `0.05 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `sao10k/l3-lunaris-8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'sao10k/l3-lunaris-8b', "roleplay" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `sao10k/l3-lunaris-8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/sao10k/l3-lunaris-8b
- https://openrouter.ai/models
