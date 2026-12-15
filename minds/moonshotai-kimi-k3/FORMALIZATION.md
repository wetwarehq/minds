# MoonshotAI: Kimi K3

- **Slug:** `moonshotai-kimi-k3`
- **Model ID:** `moonshotai/kimi-k3`
- **Provider:** `moonshotai`
- **Year:** 2026
- **Pseudotype Spike:** `"open-3t"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{moonshotai/kimi-k3}`$ is the canonical model identifier;
- $`\sigma = \texttt{open-3t}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'moonshotai/kimi-k3', "open-3t" );
};
```

**Observed capability profile:** Kimi K3 is a 2.8T parameter open-weight multimodal reasoning model from Moonshot AI. It is suited for complex coding, knowledge work, and long-horizon agentic workflows, and is particularly strong at...

## OpenRouter Stub

```sh
python3 check.py --mind moonshotai-kimi-k3
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `moonshotai/kimi-k3` (canonical slug `moonshotai/kimi-k3-20260715`)
- **Modality:** `text+image+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `1.50 USD`, completion `7.50 USD`
- **Collapsed Variants:** `moonshotai/kimi-k3:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `min_p`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `moonshotai/kimi-k3`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'moonshotai/kimi-k3', "open-3t" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `moonshotai/kimi-k3`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/moonshotai/kimi-k3
- https://openrouter.ai/models
