# Cohere: Rerank v3.5

- **Slug:** `cohere-rerank-v3-5`
- **Model ID:** `cohere/rerank-v3.5`
- **Provider:** `cohere`
- **Year:** 2026
- **Pseudotype Spike:** `"rerank"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cohere/rerank-v3.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/rerank-v3.5', "rerank" );
};
```

**Observed capability profile:** Rerank v3.5 is designed to reorder search results for improved relevance. It supports multi-aspect and semi-structured data reranking over 100+ languages. Ideal for refining results from semantic or keyword search...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-rerank-v3-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `cohere/rerank-v3.5` (canonical slug `cohere/rerank-v3.5`)
- **Modality:** `text->rerank`
- **Context Window:** `4,096` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/rerank-v3.5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/rerank-v3.5', "rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `cohere/rerank-v3.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/rerank-v3.5
- https://openrouter.ai/models
