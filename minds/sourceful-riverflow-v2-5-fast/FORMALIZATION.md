# Sourceful: Riverflow V2.5 Fast

- **Slug:** `sourceful-riverflow-v2-5-fast`
- **Model ID:** `sourceful/riverflow-v2.5-fast`
- **Provider:** `sourceful`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-image"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{sourceful/riverflow-v2.5-fast}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-image}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->image` to `/api/v1/images/generations`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'sourceful/riverflow-v2.5-fast', "fast-image" );
};
```

**Observed capability profile:** Riverflow V2.5 Fast is the speed-optimized variant of Sourceful's Riverflow 2.5 lineup, best for production deployments and latency-critical workflows. The Riverflow 2.5 series is a unified text-to-image and image-to-image family...

## OpenRouter Stub

```sh
python3 check.py --mind sourceful-riverflow-v2-5-fast
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/images/generations`
- **Model ID:** `sourceful/riverflow-v2.5-fast` (canonical slug `sourceful/riverflow-v2.5-fast`)
- **Modality:** `text+image->image`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `aspect_ratio`, `background`, `input_references`, `n`, `output_format`, `resolution`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `sourceful/riverflow-v2.5-fast`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'sourceful/riverflow-v2.5-fast', "fast-image" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/images/generations` request stub for `sourceful/riverflow-v2.5-fast`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/sourceful/riverflow-v2.5-fast
- https://openrouter.ai/models
