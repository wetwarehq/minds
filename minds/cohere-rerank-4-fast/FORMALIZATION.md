# Cohere: Rerank 4 Fast

- **Slug:** `cohere-rerank-4-fast`
- **Model ID:** `cohere/rerank-4-fast`
- **Provider:** `cohere`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-rerank"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cohere/rerank-4-fast}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/rerank-4-fast', "fast-rerank" );
};
```

**Observed capability profile:** Cohere's AI search foundation model for enhancing the relevance of information surfaced within search and RAG systems. Features a 32K context window, multilingual support across 100+ languages, no data pre-processing...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-rerank-4-fast
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `cohere/rerank-4-fast` (canonical slug `cohere/rerank-4-fast`)
- **Modality:** `text->rerank`
- **Context Window:** `32,768` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/rerank-4-fast`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/rerank-4-fast', "fast-rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `cohere/rerank-4-fast`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/rerank-4-fast
- https://openrouter.ai/models
