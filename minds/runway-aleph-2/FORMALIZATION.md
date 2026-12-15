# Runway: Aleph 2.0

- **Slug:** `runway-aleph-2`
- **Model ID:** `runway/aleph-2`
- **Provider:** `runway`
- **Year:** 2026
- **Pseudotype Spike:** `"video-edit"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{runway/aleph-2}`$ is the canonical model identifier;
- $`\sigma = \texttt{video-edit}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `video->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'runway/aleph-2', "video-edit" );
};
```

**Observed capability profile:** Runway Aleph 2.0 is an in-context video editing model from Runway. It applies text instructions and keyframe-guided edits across existing footage while preserving details that are not meant to change....

## OpenRouter Stub

```sh
python3 check.py --mind runway-aleph-2
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `runway/aleph-2` (canonical slug `runway/aleph-2-20260729`)
- **Modality:** `video->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `runway/aleph-2`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'runway/aleph-2', "video-edit" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `runway/aleph-2`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/runway/aleph-2
- https://openrouter.ai/models
