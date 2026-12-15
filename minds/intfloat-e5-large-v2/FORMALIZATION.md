# Intfloat: E5-Large-v2

- **Slug:** `intfloat-e5-large-v2`
- **Model ID:** `intfloat/e5-large-v2`
- **Provider:** `intfloat`
- **Year:** 2025
- **Pseudotype Spike:** `"dense-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{intfloat/e5-large-v2}`$ is the canonical model identifier;
- $`\sigma = \texttt{dense-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'intfloat/e5-large-v2', "dense-embed" );
};
```

**Observed capability profile:** The e5-large-v2 embedding model maps English sentences, paragraphs, and documents into a 1024-dimensional dense vector space, delivering high-accuracy semantic embeddings optimized for retrieval, semantic search, reranking, and similarity-scoring tasks.

## OpenRouter Stub

```sh
python3 check.py --mind intfloat-e5-large-v2
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `intfloat/e5-large-v2` (canonical slug `intfloat/e5-large-v2-20251117`)
- **Modality:** `text->embeddings`
- **Context Window:** `512` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.01 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `intfloat/e5-large-v2`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'intfloat/e5-large-v2', "dense-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `intfloat/e5-large-v2`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/intfloat/e5-large-v2
- https://openrouter.ai/models
