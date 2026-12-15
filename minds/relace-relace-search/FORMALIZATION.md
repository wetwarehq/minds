# Relace: Relace Search

- **Slug:** `relace-relace-search`
- **Model ID:** `relace/relace-search`
- **Provider:** `relace`
- **Year:** 2025
- **Pseudotype Spike:** `"repo-grep"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{relace/relace-search}`$ is the canonical model identifier;
- $`\sigma = \texttt{repo-grep}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'relace/relace-search', "repo-grep" );
};
```

**Observed capability profile:** The relace-search model uses 4-12 `view_file` and `grep` tools in parallel to explore a codebase and return relevant files to the user request. In contrast to RAG, relace-search performs agentic...

## OpenRouter Stub

```sh
python3 check.py --mind relace-relace-search
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `relace/relace-search` (canonical slug `relace/relace-search-20251208`)
- **Modality:** `text->text`
- **Context Window:** `256,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `1.00 USD`, completion `3.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `response_format`, `seed`, `stop`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `relace/relace-search`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'relace/relace-search', "repo-grep" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `relace/relace-search`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/relace/relace-search
- https://openrouter.ai/models
