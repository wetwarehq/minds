# NVIDIA: Nemotron 3.5 Rerank 8B

- **Slug:** `nvidia-nemotron-3-5-rerank-8b`
- **Model ID:** `nvidia/nemotron-3.5-rerank-8b`
- **Provider:** `nvidia`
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
- $`\text{id} = \texttt{nvidia/nemotron-3.5-rerank-8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{pro-rerank}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->rerank` to `/api/v1/rerank`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'nvidia/nemotron-3.5-rerank-8b', "pro-rerank" );
};
```

**Observed capability profile:** High-precision RAG document reranker (nvidia/nemotron-3.5-rerank-8b).

## OpenRouter Stub

```sh
python3 check.py --mind nvidia-nemotron-3-5-rerank-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/rerank`
- **Model ID:** `nvidia/nemotron-3.5-rerank-8b` (canonical slug `nvidia/nemotron-3.5-rerank-8b-20261021`)
- **Modality:** `text+image->rerank`
- **Context Window:** `32,768` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.05 USD`, completion `0.00 USD`
- **Collapsed Variants:** `nvidia/nemotron-3.5-rerank-8b:free`
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `nvidia/nemotron-3.5-rerank-8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'nvidia/nemotron-3.5-rerank-8b', "pro-rerank" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/rerank` request stub for `nvidia/nemotron-3.5-rerank-8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/nvidia/nemotron-3.5-rerank-8b
- https://openrouter.ai/models
