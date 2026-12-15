# Google: Veo 3.1 Fast

- **Slug:** `google-veo-3-1-fast`
- **Model ID:** `google/veo-3.1-fast`
- **Provider:** `google`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-cinema"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/veo-3.1-fast}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-cinema}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/veo-3.1-fast', "fast-cinema" );
};
```

**Observed capability profile:** Google's mid-tier video generation model balancing speed and quality. Veo 3.1 Fast generates high-quality video from text or image prompts with native synchronized audio, offering faster turnaround than Veo 3.1...

## OpenRouter Stub

```sh
python3 check.py --mind google-veo-3-1-fast
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `google/veo-3.1-fast` (canonical slug `google/veo-3.1-fast-20260320`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/veo-3.1-fast`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/veo-3.1-fast', "fast-cinema" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `google/veo-3.1-fast`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/veo-3.1-fast
- https://openrouter.ai/models
