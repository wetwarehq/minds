# Upstage: Solar Pro 4 Contributor

- **Slug:** `upstage-solar-pro-4-contributor`
- **Model ID:** `upstage/solar-pro-4-contributor`
- **Provider:** `upstage`
- **Year:** 2026
- **Pseudotype Spike:** `"deep-reasoning"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{upstage/solar-pro-4-contributor}`$ is the canonical model identifier;
- $`\sigma = \texttt{deep-reasoning}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'upstage/solar-pro-4-contributor', "deep-reasoning" );
};
```

**Observed capability profile:** Solar Pro 4 Contributor is the same Solar Pro 4 model from Upstage, offered at a lower rate in exchange for allowing Upstage to use interaction data to improve its...

## OpenRouter Stub

```sh
python3 check.py --mind upstage-solar-pro-4-contributor
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `upstage/solar-pro-4-contributor` (canonical slug `upstage/solar-pro-4-contributor-20261125`)
- **Modality:** `text->text`
- **Context Window:** `524,288` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.09 USD`, completion `0.36 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `upstage/solar-pro-4-contributor`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'upstage/solar-pro-4-contributor', "deep-reasoning" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `upstage/solar-pro-4-contributor`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/upstage/solar-pro-4-contributor
- https://openrouter.ai/models
