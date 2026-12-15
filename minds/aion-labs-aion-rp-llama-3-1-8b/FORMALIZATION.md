# AionLabs: Aion-RP 1.0 (8B)

- **Slug:** `aion-labs-aion-rp-llama-3-1-8b`
- **Model ID:** `aion-labs/aion-rp-llama-3.1-8b`
- **Provider:** `aion-labs`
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
- $`\text{id} = \texttt{aion-labs/aion-rp-llama-3.1-8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{roleplay}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'aion-labs/aion-rp-llama-3.1-8b', "roleplay" );
};
```

**Observed capability profile:** Aion-RP-Llama-3.1-8B ranks the highest in the character evaluation portion of the RPBench-Auto benchmark, a roleplaying-specific variant of Arena-Hard-Auto, where LLMs evaluate each other’s responses. It is a fine-tuned base model...

## OpenRouter Stub

```sh
python3 check.py --mind aion-labs-aion-rp-llama-3-1-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `aion-labs/aion-rp-llama-3.1-8b` (canonical slug `aion-labs/aion-rp-llama-3.1-8b`)
- **Modality:** `text->text`
- **Context Window:** `32,768` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.80 USD`, completion `1.60 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `temperature`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `aion-labs/aion-rp-llama-3.1-8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'aion-labs/aion-rp-llama-3.1-8b', "roleplay" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `aion-labs/aion-rp-llama-3.1-8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/aion-labs/aion-rp-llama-3.1-8b
- https://openrouter.ai/models
