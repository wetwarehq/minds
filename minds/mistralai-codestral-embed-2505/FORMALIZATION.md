# Mistral: Codestral Embed 2505

- **Slug:** `mistralai-codestral-embed-2505`
- **Model ID:** `mistralai/codestral-embed-2505`
- **Provider:** `mistralai`
- **Year:** 2025
- **Pseudotype Spike:** `"code-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mistralai/codestral-embed-2505}`$ is the canonical model identifier;
- $`\sigma = \texttt{code-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mistralai/codestral-embed-2505', "code-embed" );
};
```

**Observed capability profile:** Mistral Codestral Embed is specially designed for code, perfect for embedding code databases, repositories, and powering coding assistants with state-of-the-art retrieval.

## OpenRouter Stub

```sh
python3 check.py --mind mistralai-codestral-embed-2505
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `mistralai/codestral-embed-2505` (canonical slug `mistralai/codestral-embed-2505`)
- **Modality:** `text->embeddings`
- **Context Window:** `8,192` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.15 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mistralai/codestral-embed-2505`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mistralai/codestral-embed-2505', "code-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `mistralai/codestral-embed-2505`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mistralai/codestral-embed-2505
- https://openrouter.ai/models
