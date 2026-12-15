# OpenAI: Text Embedding Ada 002

- **Slug:** `openai-text-embedding-ada-002`
- **Model ID:** `openai/text-embedding-ada-002`
- **Provider:** `openai`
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
- $`\text{id} = \texttt{openai/text-embedding-ada-002}`$ is the canonical model identifier;
- $`\sigma = \texttt{dense-embed}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->embeddings` to `/api/v1/embeddings`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/text-embedding-ada-002', "dense-embed" );
};
```

**Observed capability profile:** text-embedding-ada-002 is OpenAI's legacy text embedding model.

## OpenRouter Stub

```sh
python3 check.py --mind openai-text-embedding-ada-002
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/embeddings`
- **Model ID:** `openai/text-embedding-ada-002` (canonical slug `openai/text-embedding-ada-002`)
- **Modality:** `text->embeddings`
- **Context Window:** `8,192` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `openai/text-embedding-ada-002`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/text-embedding-ada-002', "dense-embed" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/embeddings` request stub for `openai/text-embedding-ada-002`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/openai/text-embedding-ada-002
- https://openrouter.ai/models
