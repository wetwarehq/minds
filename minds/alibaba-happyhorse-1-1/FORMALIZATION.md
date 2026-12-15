# Alibaba: HappyHorse 1.1

- **Slug:** `alibaba-happyhorse-1-1`
- **Model ID:** `alibaba/happyhorse-1.1`
- **Provider:** `alibaba`
- **Year:** 2026
- **Pseudotype Spike:** `"video-gen"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{alibaba/happyhorse-1.1}`$ is the canonical model identifier;
- $`\sigma = \texttt{video-gen}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'alibaba/happyhorse-1.1', "video-gen" );
};
```

**Observed capability profile:** HappyHorse 1.1 is a video generation model from Alibaba. It generates short videos from a text prompt, a single starting image, or a set of reference images, with output up...

## OpenRouter Stub

```sh
python3 check.py --mind alibaba-happyhorse-1-1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `alibaba/happyhorse-1.1` (canonical slug `alibaba/happyhorse-1.1-20260624`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `alibaba/happyhorse-1.1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'alibaba/happyhorse-1.1', "video-gen" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `alibaba/happyhorse-1.1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/alibaba/happyhorse-1.1
- https://openrouter.ai/models
