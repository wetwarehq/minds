# VoyageAI by MongoDB: rerank-3

- **Slug:** `mongodb-rerank-3`
- **Model ID:** `mongodb/rerank-3`
- **Provider:** `mongodb`
- **Year:** 2026
- **Pseudotype Spike:** `"pro-rerank"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mongodb/rerank-3}`$ is the canonical model identifier;
- $`\sigma = \texttt{pro-rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mongodb/rerank-3', "pro-rerank" );
};
```

**Observed capability profile:** rerank-3 is a reranker optimized for quality and a drop-in upgrade to rerank-2.5, improving on it by 0.80% NDCG@10 on average across domain evaluations and by 3.35% on long-document evaluations,...

## OpenRouter Stub

```sh
python3 check.py --mind mongodb-rerank-3
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `mongodb/rerank-3` (canonical slug `voyageai/rerank-3-20260930`)
- **Modality:** `text->rerank`
- **Context Window:** `32,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.05 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mongodb/rerank-3`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mongodb/rerank-3', "pro-rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `mongodb/rerank-3`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mongodb/rerank-3
- https://openrouter.ai/models
