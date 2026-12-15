# MoonshotAI: Kimi K3.1 Pro

- **Slug:** `moonshotai-kimi-k3-1-pro`
- **Model ID:** `moonshotai/kimi-k3.1-pro`
- **Provider:** `moonshotai`
- **Year:** 2026
- **Pseudotype Spike:** `"cad-3d"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{moonshotai/kimi-k3.1-pro}`$ is the canonical model identifier;
- $`\sigma = \texttt{cad-3d}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'moonshotai/kimi-k3.1-pro', "cad-3d" );
};
```

**Observed capability profile:** Kimi K3.1 Pro is Moonshot AI's flagship open-weight multimodal reasoning model and a post-trained successor to Kimi K3, with a 1M-token context window. It is built for long-horizon coding, 3D...

## OpenRouter Stub

```sh
python3 check.py --mind moonshotai-kimi-k3-1-pro
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `moonshotai/kimi-k3.1-pro` (canonical slug `moonshotai/kimi-k3.1-pro-20261023`)
- **Modality:** `text+image+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.21 USD`, completion `8.10 USD`
- **Collapsed Variants:** `moonshotai/kimi-k3.1-pro:batch`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `min_p`, `parallel_tool_calls`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `moonshotai/kimi-k3.1-pro`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'moonshotai/kimi-k3.1-pro', "cad-3d" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `moonshotai/kimi-k3.1-pro`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/moonshotai/kimi-k3.1-pro
- https://openrouter.ai/models
