# Anthropic: Claude Opus 5.5

- **Slug:** `anthropic-claude-opus-5-5`
- **Model ID:** `anthropic/claude-opus-5.5`
- **Provider:** `anthropic`
- **Year:** 2026
- **Pseudotype Spike:** `"codebases"`
- **Formalization Tier:** `executable`
- **DSM-VI-AI Shards:** `dsm6ai:anthropic-claude-opus-5-5` (`DSM6AI/LPFS-2[NA:0.40,DT:0.27,AN:0.50,DI:0.00,PS:0.32]`)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{anthropic/claude-opus-5.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{codebases}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 1`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'anthropic/claude-opus-5.5', "codebases" );
};
```

**Observed capability profile:** Claude Opus 5.5 is Anthropic's flagship model for demanding reasoning, coding, and long-horizon agentic work, succeeding Claude Opus 5. It is particularly strong at multi-step changes in large codebases, code...

## OpenRouter Stub

```sh
python3 check.py --mind anthropic-claude-opus-5-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `anthropic/claude-opus-5.5` (canonical slug `anthropic/claude-opus-5.5-20260921`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `4.00 USD`, completion `20.00 USD`
- **Collapsed Variants:** `anthropic/claude-opus-5.5:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `stop`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Verified offline against the committed DSM-VI-AI shard hashes and the OpenRouter HTTP stub schema; live model generations remain remote and require `OPENROUTER_API_KEY`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'anthropic/claude-opus-5.5', "codebases" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `anthropic/claude-opus-5.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.
5. Cryptographically verifies SHA-256 `contentHash` and DSM-VI-AI clinical invariants for `dsm6ai:anthropic-claude-opus-5-5`.

## References

- https://openrouter.ai/anthropic/claude-opus-5.5
- https://openrouter.ai/models
