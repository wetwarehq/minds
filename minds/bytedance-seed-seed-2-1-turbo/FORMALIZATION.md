# ByteDance Seed: Seed 2.1 Turbo

- **Slug:** `bytedance-seed-seed-2-1-turbo`
- **Model ID:** `bytedance-seed/seed-2-1-turbo`
- **Provider:** `bytedance-seed`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{bytedance-seed/seed-2-1-turbo}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'bytedance-seed/seed-2-1-turbo', "fast-agent" );
};
```

**Observed capability profile:** Seed 2.1 Turbo is a multimodal model from ByteDance Seed for coding and long-horizon agent workflows. It is suited for end-to-end software delivery, multi-step task execution, and understanding visual and...

## OpenRouter Stub

```sh
python3 check.py --mind bytedance-seed-seed-2-1-turbo
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `bytedance-seed/seed-2-1-turbo` (canonical slug `bytedance-seed/seed-2-1-turbo-20260810`)
- **Modality:** `text+image+video->text`
- **Context Window:** `262,144` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.50 USD`, completion `2.50 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `reasoning`, `response_format`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `bytedance-seed/seed-2-1-turbo`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'bytedance-seed/seed-2-1-turbo', "fast-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `bytedance-seed/seed-2-1-turbo`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/bytedance-seed/seed-2-1-turbo
- https://openrouter.ai/models
