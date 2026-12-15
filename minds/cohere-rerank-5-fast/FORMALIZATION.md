# Cohere: Rerank 5 Fast

- **Slug:** `cohere-rerank-5-fast`
- **Model ID:** `cohere/rerank-5-fast`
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
- $`\text{id} = \texttt{cohere/rerank-5-fast}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/rerank-5-fast', "fast-rerank" );
};
```

**Observed capability profile:** Rerank 5 Fast is the low-latency tier of Cohere's Rerank 5 family of reranking models. It scores and reorders candidate documents against a query and is suited for high-throughput retrieval...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-rerank-5-fast
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `cohere/rerank-5-fast` (canonical slug `cohere/rerank-5-fast-20261028`)
- **Modality:** `text->rerank`
- **Context Window:** `32,768` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.02 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/rerank-5-fast`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/rerank-5-fast', "fast-rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `cohere/rerank-5-fast`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/rerank-5-fast
- https://openrouter.ai/models
