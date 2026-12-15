# Upstage: Solar Pro 4

- **Slug:** `upstage-solar-pro4`
- **Model ID:** `upstage/solar-pro4`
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
- $`\text{id} = \texttt{upstage/solar-pro4}`$ is the canonical model identifier;
- $`\sigma = \texttt{deep-reasoning}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'upstage/solar-pro4', "deep-reasoning" );
};
```

**Observed capability profile:** Solar Pro 4 is Upstage's cost-efficient large language model, featuring a 524K context window. It is built for long-horizon tasks and agentic workflows, with strong capabilities in office productivity, document-intensive...

## OpenRouter Stub

```sh
python3 check.py --mind upstage-solar-pro4
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `upstage/solar-pro4` (canonical slug `upstage/solar-pro4-20260810`)
- **Modality:** `text->text`
- **Context Window:** `524,288` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.15 USD`, completion `0.60 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `upstage/solar-pro4`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'upstage/solar-pro4', "deep-reasoning" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `upstage/solar-pro4`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/upstage/solar-pro4
- https://openrouter.ai/models
