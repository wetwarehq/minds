# Meta: Muse Glimmer 30B

- **Slug:** `meta-muse-glimmer-30b`
- **Model ID:** `meta/muse-glimmer-30b`
- **Provider:** `meta`
- **Year:** 2026
- **Pseudotype Spike:** `"agent-coding"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta/muse-glimmer-30b}`$ is the canonical model identifier;
- $`\sigma = \texttt{agent-coding}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta/muse-glimmer-30b', "agent-coding" );
};
```

**Observed capability profile:** Muse Glimmer 30B is a dense, open-weight multimodal model from Meta Superintelligence Labs, distilled from Muse Spark and optimized for autonomous agents on consumer hardware. It is suited for long-horizon...

## OpenRouter Stub

```sh
python3 check.py --mind meta-muse-glimmer-30b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta/muse-glimmer-30b` (canonical slug `meta/muse-glimmer-30b-20260810`)
- **Modality:** `text+image->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.13 USD`, completion `0.90 USD`
- **Collapsed Variants:** `meta/muse-glimmer-30b:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `seed`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta/muse-glimmer-30b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta/muse-glimmer-30b', "agent-coding" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta/muse-glimmer-30b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta/muse-glimmer-30b
- https://openrouter.ai/models
