# Z.ai: GLM 4.5 Air

- **Slug:** `z-ai-glm-4-5-air`
- **Model ID:** `z-ai/glm-4.5-air`
- **Provider:** `z-ai`
- **Year:** 2025
- **Pseudotype Spike:** `"fast-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{z-ai/glm-4.5-air}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'z-ai/glm-4.5-air', "fast-open" );
};
```

**Observed capability profile:** GLM-4.5-Air is the lightweight variant of our latest flagship model family, also purpose-built for agent-centric applications. Like GLM-4.5, it adopts the Mixture-of-Experts (MoE) architecture but with a more compact parameter...

## OpenRouter Stub

```sh
python3 check.py --mind z-ai-glm-4-5-air
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `z-ai/glm-4.5-air` (canonical slug `z-ai/glm-4.5-air`)
- **Modality:** `text->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.20 USD`, completion `1.10 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `reasoning`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `z-ai/glm-4.5-air`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'z-ai/glm-4.5-air', "fast-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `z-ai/glm-4.5-air`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/z-ai/glm-4.5-air
- https://openrouter.ai/models
