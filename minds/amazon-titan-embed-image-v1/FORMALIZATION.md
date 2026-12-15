# Amazon: Titan Multimodal Embeddings G1

- **Slug:** `amazon-titan-embed-image-v1`
- **Model ID:** `amazon/titan-embed-image-v1`
- **Provider:** `amazon`
- **Year:** 2026
- **Pseudotype Spike:** `"multimodal-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{amazon/titan-embed-image-v1}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'amazon/titan-embed-image-v1', "multimodal-embed" );
};
```

**Observed capability profile:** Amazon Titan Multimodal Embeddings G1 embeds text, images, or text and image together into a shared vector space for multimodal search and recommendation. Images are sent as base64 (up to...

## OpenRouter Stub

```sh
python3 check.py --mind amazon-titan-embed-image-v1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `amazon/titan-embed-image-v1` (canonical slug `amazon/titan-embed-image-v1-20261026`)
- **Modality:** `text+image->embeddings`
- **Context Window:** `128` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.80 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `amazon/titan-embed-image-v1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'amazon/titan-embed-image-v1', "multimodal-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `amazon/titan-embed-image-v1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/amazon/titan-embed-image-v1
- https://openrouter.ai/models
