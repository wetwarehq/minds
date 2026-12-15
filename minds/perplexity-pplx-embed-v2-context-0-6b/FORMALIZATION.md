# Perplexity: Embed V2 Context 0.6B

- **Slug:** `perplexity-pplx-embed-v2-context-0-6b`
- **Model ID:** `perplexity/pplx-embed-v2-context-0.6b`
- **Provider:** `perplexity`
- **Year:** 2026
- **Pseudotype Spike:** `"multimodal-embed"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{perplexity/pplx-embed-v2-context-0.6b}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'perplexity/pplx-embed-v2-context-0.6b', "multimodal-embed" );
};
```

**Observed capability profile:** pplx-embed-v2-context-0.6b is a compact multimodal contextual embedding model from Perplexity for retrieval over text, images, and visual documents. It is the cost-efficient sibling of pplx-embed-v2-context-9b and is suited for high-volume...

## OpenRouter Stub

```sh
python3 check.py --mind perplexity-pplx-embed-v2-context-0-6b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `perplexity/pplx-embed-v2-context-0.6b` (canonical slug `perplexity/pplx-embed-v2-context-0.6b-20261120`)
- **Modality:** `text+image->embeddings`
- **Context Window:** `32,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.02 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `perplexity/pplx-embed-v2-context-0.6b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'perplexity/pplx-embed-v2-context-0.6b', "multimodal-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `perplexity/pplx-embed-v2-context-0.6b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/perplexity/pplx-embed-v2-context-0.6b
- https://openrouter.ai/models
