# Sentence Transformers: multi-qa-mpnet-base-dot-v1

- **Slug:** `sentence-transformers-multi-qa-mpnet-base-dot-v1`
- **Model ID:** `sentence-transformers/multi-qa-mpnet-base-dot-v1`
- **Provider:** `sentence-transformers`
- **Year:** 2025
- **Pseudotype Spike:** `"compact-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{sentence-transformers/multi-qa-mpnet-base-dot-v1}`$ is the canonical model identifier;
- $`\sigma = \texttt{compact-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'sentence-transformers/multi-qa-mpnet-base-dot-v1', "compact-embed" );
};
```

**Observed capability profile:** The multi-qa-mpnet-base-dot-v1 embedding model transforms sentences and short paragraphs into a 768-dimensional dense vector space, generating high-quality semantic embeddings optimized for question-and-answer retrieval, semantic search, and similarity-scoring across diverse content.

## OpenRouter Stub

```sh
python3 check.py --mind sentence-transformers-multi-qa-mpnet-base-dot-v1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `sentence-transformers/multi-qa-mpnet-base-dot-v1` (canonical slug `sentence-transformers/multi-qa-mpnet-base-dot-v1-20251117`)
- **Modality:** `text->embeddings`
- **Context Window:** `512` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.0050 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `sentence-transformers/multi-qa-mpnet-base-dot-v1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'sentence-transformers/multi-qa-mpnet-base-dot-v1', "compact-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `sentence-transformers/multi-qa-mpnet-base-dot-v1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/sentence-transformers/multi-qa-mpnet-base-dot-v1
- https://openrouter.ai/models
