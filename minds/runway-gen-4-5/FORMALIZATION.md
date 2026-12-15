# Runway: Gen-4.5

- **Slug:** `runway-gen-4-5`
- **Model ID:** `runway/gen-4.5`
- **Provider:** `runway`
- **Year:** 2026
- **Pseudotype Spike:** `"cinema-motion"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{runway/gen-4.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{cinema-motion}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'runway/gen-4.5', "cinema-motion" );
};
```

**Observed capability profile:** Runway Gen-4.5 is a video generation model from Runway for text-to-video and image-to-video workflows. It is designed for cinematic scene creation with strong motion quality, visual fidelity, and prompt adherence....

## OpenRouter Stub

```sh
python3 check.py --mind runway-gen-4-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `runway/gen-4.5` (canonical slug `runway/gen-4.5-20260729`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `runway/gen-4.5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'runway/gen-4.5', "cinema-motion" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `runway/gen-4.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/runway/gen-4.5
- https://openrouter.ai/models
