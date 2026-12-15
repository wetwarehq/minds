# Upstage: Solar Mini 4.5

- **Slug:** `upstage-solar-mini-4-5`
- **Model ID:** `upstage/solar-mini-4-5`
- **Provider:** `upstage`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{upstage/solar-mini-4-5}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'upstage/solar-mini-4-5', "fast-agent" );
};
```

**Observed capability profile:** Solar Mini 4.5 is Upstage's compact language model, built on a proprietary mixture-of-experts architecture with 34B total and 3B active parameters and a 524K context window. It is a step...

## OpenRouter Stub

```sh
python3 check.py --mind upstage-solar-mini-4-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `upstage/solar-mini-4-5` (canonical slug `upstage/solar-mini-4-5-20261125`)
- **Modality:** `text->text`
- **Context Window:** `524,288` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.01 USD`, completion `0.04 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `upstage/solar-mini-4-5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'upstage/solar-mini-4-5', "fast-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `upstage/solar-mini-4-5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/upstage/solar-mini-4-5
- https://openrouter.ai/models
