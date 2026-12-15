# Anthropic: Claude Sonnet 4.6

- **Slug:** `anthropic-claude-sonnet-4-6`
- **Model ID:** `anthropic/claude-sonnet-4.6`
- **Provider:** `anthropic`
- **Year:** 2026
- **Pseudotype Spike:** `"daily-driver"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{anthropic/claude-sonnet-4.6}`$ is the canonical model identifier;
- $`\sigma = \texttt{daily-driver}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'anthropic/claude-sonnet-4.6', "daily-driver" );
};
```

**Observed capability profile:** Sonnet 4.6 is Anthropic's most capable Sonnet-class model yet, with frontier performance across coding, agents, and professional work. It excels at iterative development, complex codebase navigation, end-to-end project management with...

## OpenRouter Stub

```sh
python3 check.py --mind anthropic-claude-sonnet-4-6
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `anthropic/claude-sonnet-4.6` (canonical slug `anthropic/claude-4.6-sonnet-20260217`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `3.00 USD`, completion `15.00 USD`
- **Collapsed Variants:** `anthropic/claude-sonnet-4.6:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `anthropic/claude-sonnet-4.6`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'anthropic/claude-sonnet-4.6', "daily-driver" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `anthropic/claude-sonnet-4.6`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/anthropic/claude-sonnet-4.6
- https://openrouter.ai/models
