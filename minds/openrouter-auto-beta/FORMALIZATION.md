# Auto Router (Beta)

- **Slug:** `openrouter-auto-beta`
- **Model ID:** `openrouter/auto-beta`
- **Provider:** `openrouter`
- **Year:** 2026
- **Pseudotype Spike:** `"image-gen"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openrouter/auto-beta}`$ is the canonical model identifier;
- $`\sigma = \texttt{image-gen}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+audio+video->text+image` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openrouter/auto-beta', "image-gen" );
};
```

**Observed capability profile:** The experimental version of our Auto Router where we test new improvements. Use it to get the latest and greatest version of our general purpose auto router, but expect beta...

## OpenRouter Stub

```sh
python3 check.py --mind openrouter-auto-beta
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openrouter/auto-beta` (canonical slug `openrouter/auto-beta`)
- **Modality:** `text+image+file+audio+video->text+image`
- **Context Window:** `2,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `dynamic USD`, completion `dynamic USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_completion_tokens`, `max_tokens`, `min_p`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openrouter/auto-beta`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openrouter/auto-beta', "image-gen" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openrouter/auto-beta`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openrouter/auto-beta
- https://openrouter.ai/models
