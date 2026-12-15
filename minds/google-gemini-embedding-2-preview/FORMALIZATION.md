# Google: Gemini Embedding 2 Preview

- **Slug:** `google-gemini-embedding-2-preview`
- **Model ID:** `google/gemini-embedding-2-preview`
- **Provider:** `google`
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
- $`\text{id} = \texttt{google/gemini-embedding-2-preview}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+audio+video->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemini-embedding-2-preview', "multimodal-embed" );
};
```

**Observed capability profile:** Gemini Embedding 2 Preview is Google's first multimodal embedding model. We currently support mapping text and images into a unified vector space for semantic search and retrieval-augmented generation (RAG). It...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemini-embedding-2-preview
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `google/gemini-embedding-2-preview` (canonical slug `google/gemini-embedding-2-preview`)
- **Modality:** `text+image+file+audio+video->embeddings`
- **Context Window:** `8,192` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.20 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/gemini-embedding-2-preview`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemini-embedding-2-preview', "multimodal-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `google/gemini-embedding-2-preview`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/gemini-embedding-2-preview
- https://openrouter.ai/models
