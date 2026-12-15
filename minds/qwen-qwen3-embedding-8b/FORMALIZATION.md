# Qwen: Qwen3 Embedding 8B

- **Slug:** `qwen-qwen3-embedding-8b`
- **Model ID:** `qwen/qwen3-embedding-8b`
- **Provider:** `qwen`
- **Year:** 2025
- **Pseudotype Spike:** `"dense-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen3-embedding-8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{dense-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3-embedding-8b', "dense-embed" );
};
```

**Observed capability profile:** The Qwen3 Embedding model series is the latest proprietary model of the Qwen family, specifically designed for text embedding and ranking tasks. This series inherits the exceptional multilingual capabilities, long-text...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-embedding-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `qwen/qwen3-embedding-8b` (canonical slug `qwen/qwen3-embedding-8b`)
- **Modality:** `text->embeddings`
- **Context Window:** `40,960` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.01 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen3-embedding-8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3-embedding-8b', "dense-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `qwen/qwen3-embedding-8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen3-embedding-8b
- https://openrouter.ai/models
