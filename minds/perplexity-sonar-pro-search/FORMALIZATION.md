# Perplexity: Sonar Pro Search

- **Slug:** `perplexity-sonar-pro-search`
- **Model ID:** `perplexity/sonar-pro-search`
- **Provider:** `perplexity`
- **Year:** 2025
- **Pseudotype Spike:** `"web-search"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{perplexity/sonar-pro-search}`$ is the canonical model identifier;
- $`\sigma = \texttt{web-search}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'perplexity/sonar-pro-search', "web-search" );
};
```

**Observed capability profile:** Exclusively available on the OpenRouter API, Sonar Pro's new Pro Search mode is Perplexity's most advanced agentic search system. It is designed for deeper reasoning and analysis. Pricing is based...

## OpenRouter Stub

```sh
python3 check.py --mind perplexity-sonar-pro-search
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `perplexity/sonar-pro-search` (canonical slug `perplexity/sonar-pro-search`)
- **Modality:** `text+image->text`
- **Context Window:** `200,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `3.00 USD`, completion `15.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `presence_penalty`, `reasoning`, `structured_outputs`, `temperature`, `top_k`, `top_p`, `web_search_options`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `perplexity/sonar-pro-search`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'perplexity/sonar-pro-search', "web-search" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `perplexity/sonar-pro-search`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/perplexity/sonar-pro-search
- https://openrouter.ai/models
