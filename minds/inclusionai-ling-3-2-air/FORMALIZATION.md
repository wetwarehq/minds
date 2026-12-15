# inclusionAI: Ling 3.2 Air

- **Slug:** `inclusionai-ling-3-2-air`
- **Model ID:** `inclusionai/ling-3.2-air`
- **Provider:** `inclusionai`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{inclusionai/ling-3.2-air}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'inclusionai/ling-3.2-air', "fast-open" );
};
```

**Observed capability profile:** Ling-3.2-air is an open-weight, native multimodal model from inclusionAI designed to combine computational efficiency with strong reasoning, workflow automation, and professional document understanding. It employs a hybrid-linear Mixture-of-Experts (MoE) architecture...

## OpenRouter Stub

```sh
python3 check.py --mind inclusionai-ling-3-2-air
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `inclusionai/ling-3.2-air` (canonical slug `inclusionai/ling-3.2-air-20261125`)
- **Modality:** `text+image->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.50 USD`, completion `1.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `repetition_penalty`, `seed`, `stop`, `temperature`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `inclusionai/ling-3.2-air`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'inclusionai/ling-3.2-air', "fast-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `inclusionai/ling-3.2-air`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/inclusionai/ling-3.2-air
- https://openrouter.ai/models
