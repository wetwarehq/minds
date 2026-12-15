# Alibaba: Wan 3.0 Prime

- **Slug:** `alibaba-wan-3-0-prime`
- **Model ID:** `alibaba/wan-3.0-prime`
- **Provider:** `alibaba`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{alibaba/wan-3.0-prime}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'alibaba/wan-3.0-prime', "fast-video" );
};
```

**Observed capability profile:** Wan 3.0 Prime is a fast-mode variant of Wan 3.0 from Alibaba. It supports text-to-video and first-frame image-to-video generation.

## OpenRouter Stub

```sh
python3 check.py --mind alibaba-wan-3-0-prime
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `alibaba/wan-3.0-prime` (canonical slug `alibaba/wan-3.0-prime-20260827`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `alibaba/wan-3.0-prime`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'alibaba/wan-3.0-prime', "fast-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `alibaba/wan-3.0-prime`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/alibaba/wan-3.0-prime
- https://openrouter.ai/models
