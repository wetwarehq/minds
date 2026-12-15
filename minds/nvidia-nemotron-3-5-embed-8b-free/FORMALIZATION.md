# NVIDIA: Nemotron 3.5 Embed 8B (free)

- **Slug:** `nvidia-nemotron-3-5-embed-8b-free`
- **Model ID:** `nvidia/nemotron-3.5-embed-8b:free`
- **Provider:** `nvidia`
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
- $`\text{id} = \texttt{nvidia/nemotron-3.5-embed-8b:free}`$ is the canonical model identifier;
- $`\sigma = \texttt{multimodal-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'nvidia/nemotron-3.5-embed-8b:free', "multimodal-embed" );
};
```

**Observed capability profile:** Nemotron 3.5 Embed 8B is a multimodal embedding model from NVIDIA for multilingual retrieval over text and document page images (tables, charts, infographics). Queries are text and documents can be...

## OpenRouter Stub

```sh
python3 check.py --mind nvidia-nemotron-3-5-embed-8b-free
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `nvidia/nemotron-3.5-embed-8b:free` (canonical slug `nvidia/nemotron-3.5-embed-8b-20261021`)
- **Modality:** `text+image->embeddings`
- **Context Window:** `32,768` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `nvidia/nemotron-3.5-embed-8b:free`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'nvidia/nemotron-3.5-embed-8b:free', "multimodal-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `nvidia/nemotron-3.5-embed-8b:free`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/nvidia/nemotron-3.5-embed-8b:free
- https://openrouter.ai/models
