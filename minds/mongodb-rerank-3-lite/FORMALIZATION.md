# VoyageAI by MongoDB: rerank-3-lite

- **Slug:** `mongodb-rerank-3-lite`
- **Model ID:** `mongodb/rerank-3-lite`
- **Provider:** `mongodb`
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
- $`\text{id} = \texttt{mongodb/rerank-3-lite}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mongodb/rerank-3-lite', "fast-rerank" );
};
```

**Observed capability profile:** rerank-3-lite is a reranker optimized for both latency and quality and a drop-in upgrade to rerank-2.5-lite, improving on it by 0.94% NDCG@10 on average across domain evaluations and by 1.86%...

## OpenRouter Stub

```sh
python3 check.py --mind mongodb-rerank-3-lite
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `mongodb/rerank-3-lite` (canonical slug `voyageai/rerank-3-lite-20260930`)
- **Modality:** `text->rerank`
- **Context Window:** `32,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.02 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mongodb/rerank-3-lite`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mongodb/rerank-3-lite', "fast-rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `mongodb/rerank-3-lite`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mongodb/rerank-3-lite
- https://openrouter.ai/models
