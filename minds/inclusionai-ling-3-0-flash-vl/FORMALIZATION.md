# inclusionAI: Ling 3.0 Flash VL

- **Slug:** `inclusionai-ling-3-0-flash-vl`
- **Model ID:** `inclusionai/ling-3.0-flash-vl`
- **Provider:** `inclusionai`
- **Year:** 2026
- **Pseudotype Spike:** `"vision-vl"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{inclusionai/ling-3.0-flash-vl}`$ is the canonical model identifier;
- $`\sigma = \texttt{vision-vl}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'inclusionai/ling-3.0-flash-vl', "vision-vl" );
};
```

**Observed capability profile:** Ling 3.0 Flash VL builds on Ling 3.0 Flash (124B total / 5.5B active MoE from InclusionAI), further strengthening its language capabilities while adding native visual perception and advanced visual...

## OpenRouter Stub

```sh
python3 check.py --mind inclusionai-ling-3-0-flash-vl
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `inclusionai/ling-3.0-flash-vl` (canonical slug `inclusionai/ling-3.0-flash-vl-20260910`)
- **Modality:** `text+image+video->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.06 USD`, completion `0.18 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `inclusionai/ling-3.0-flash-vl`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'inclusionai/ling-3.0-flash-vl', "vision-vl" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `inclusionai/ling-3.0-flash-vl`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/inclusionai/ling-3.0-flash-vl
- https://openrouter.ai/models
