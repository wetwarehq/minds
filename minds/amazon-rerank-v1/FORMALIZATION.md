# Amazon: Rerank 1.0

- **Slug:** `amazon-rerank-v1`
- **Model ID:** `amazon/rerank-v1`
- **Provider:** `amazon`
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
- $`\text{id} = \texttt{amazon/rerank-v1}`$ is the canonical model identifier;
- $`\sigma = \texttt{rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'amazon/rerank-v1', "rerank" );
};
```

**Observed capability profile:** Amazon Rerank 1.0 is a text reranking model from Amazon. Given a query and a list of documents, it scores each document for relevance so search and retrieval-augmented generation pipelines...

## OpenRouter Stub

```sh
python3 check.py --mind amazon-rerank-v1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `amazon/rerank-v1` (canonical slug `amazon/rerank-v1-20261203`)
- **Modality:** `text->rerank`
- **Context Window:** `512` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `amazon/rerank-v1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'amazon/rerank-v1', "rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `amazon/rerank-v1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/amazon/rerank-v1
- https://openrouter.ai/models
