# Alibaba: HappyWan

- **Slug:** `alibaba-happywan`
- **Model ID:** `alibaba/happywan`
- **Provider:** `alibaba`
- **Year:** 2026
- **Pseudotype Spike:** `"ref50-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{alibaba/happywan}`$ is the canonical model identifier;
- $`\sigma = \texttt{ref50-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'alibaba/happywan', "ref50-video" );
};
```

**Observed capability profile:** HappyWan is an all-in-one video generation model from Alibaba. It covers text-to-video, image-to-video from a first frame, a last frame, or both, and reference-to-video generation guided by up to 50...

## OpenRouter Stub

```sh
python3 check.py --mind alibaba-happywan
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `alibaba/happywan` (canonical slug `alibaba/happywan-20261207`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `alibaba/happywan`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'alibaba/happywan', "ref50-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `alibaba/happywan`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/alibaba/happywan
- https://openrouter.ai/models
