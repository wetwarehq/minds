# Z.ai: GLM 5 Turbo

- **Slug:** `z-ai-glm-5-turbo`
- **Model ID:** `z-ai/glm-5-turbo`
- **Provider:** `z-ai`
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
- $`\text{id} = \texttt{z-ai/glm-5-turbo}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'z-ai/glm-5-turbo', "fast-agent" );
};
```

**Observed capability profile:** GLM-5 Turbo is a new model from Z.ai designed for fast inference and strong performance in agent-driven environments such as OpenClaw scenarios. It is deeply optimized for real-world agent workflows...

## OpenRouter Stub

```sh
python3 check.py --mind z-ai-glm-5-turbo
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `z-ai/glm-5-turbo` (canonical slug `z-ai/glm-5-turbo-20260315`)
- **Modality:** `text->text`
- **Context Window:** `202,752` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `1.20 USD`, completion `4.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `response_format`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `z-ai/glm-5-turbo`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'z-ai/glm-5-turbo', "fast-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `z-ai/glm-5-turbo`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/z-ai/glm-5-turbo
- https://openrouter.ai/models
