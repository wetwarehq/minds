# Meta: Muse Spark 1.2 Contributor

- **Slug:** `meta-muse-spark-1-2-contributor`
- **Model ID:** `meta/muse-spark-1.2-contributor`
- **Provider:** `meta`
- **Year:** 2026
- **Pseudotype Spike:** `"long-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta/muse-spark-1.2-contributor}`$ is the canonical model identifier;
- $`\sigma = \texttt{long-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta/muse-spark-1.2-contributor', "long-video" );
};
```

**Observed capability profile:** Muse Spark 1.2 contributor tier is a reasoning model from Meta designed for developers who want to start building at an even lower cost. It’s meaningfully cheaper than Muse Spark...

## OpenRouter Stub

```sh
python3 check.py --mind meta-muse-spark-1-2-contributor
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta/muse-spark-1.2-contributor` (canonical slug `meta/muse-spark-1.2-contributor-20260805`)
- **Modality:** `text+image+file+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.20 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta/muse-spark-1.2-contributor`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta/muse-spark-1.2-contributor', "long-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta/muse-spark-1.2-contributor`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta/muse-spark-1.2-contributor
- https://openrouter.ai/models
