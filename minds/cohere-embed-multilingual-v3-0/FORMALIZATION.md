# Cohere: Embed Multilingual v3

- **Slug:** `cohere-embed-multilingual-v3-0`
- **Model ID:** `cohere/embed-multilingual-v3.0`
- **Provider:** `cohere`
- **Year:** 2026
- **Pseudotype Spike:** `"multilingual-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cohere/embed-multilingual-v3.0}`$ is the canonical model identifier;
- $`\sigma = \texttt{multilingual-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/embed-multilingual-v3.0', "multilingual-embed" );
};
```

**Observed capability profile:** Embed Multilingual v3 is Cohere's text embedding model for more than 100 languages. It returns 1,024-dimension vectors in a shared space across languages, for multilingual and cross-lingual search, retrieval-augmented generation,...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-embed-multilingual-v3-0
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `cohere/embed-multilingual-v3.0` (canonical slug `cohere/embed-multilingual-v3.0-20261203`)
- **Modality:** `text->embeddings`
- **Context Window:** `512` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/embed-multilingual-v3.0`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/embed-multilingual-v3.0', "multilingual-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `cohere/embed-multilingual-v3.0`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/embed-multilingual-v3.0
- https://openrouter.ai/models
