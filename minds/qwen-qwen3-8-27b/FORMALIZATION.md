# Qwen: Qwen3.8 27B

- **Slug:** `qwen-qwen3-8-27b`
- **Model ID:** `qwen/qwen3.8-27b`
- **Provider:** `qwen`
- **Year:** 2026
- **Pseudotype Spike:** `"dense-vl"`
- **Formalization Tier:** `executable`
- **DSM-VI-AI Shards:** `dsm6ai:qwen-qwen3-8-27b` (`DSM6AI/LPFS-1[NA:0.30,DT:0.15,AN:0.70,DI:0.57,PS:0.07]+E`), `dsm6ai:qwen-qwen3-8-27b-sp-fabc5c9f` (`DSM6AI/LPFS-2[NA:0.37,DT:0.41,AN:0.67,DI:1.00,PS:0.21]`)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen3.8-27b}`$ is the canonical model identifier;
- $`\sigma = \texttt{dense-vl}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 2`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3.8-27b', "dense-vl" );
};
```

**Observed capability profile:** Qwen3.8 27B is an open-weight dense vision-language model from Qwen. It is suited for coding, professional workflows, research, multimodal interaction, and long-running agent tasks, with flexible thinking that can be...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-8-27b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen3.8-27b` (canonical slug `qwen/qwen3.8-27b-20260814`)
- **Modality:** `text+image+video->text`
- **Context Window:** `1,024,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `1.50 USD`
- **Collapsed Variants:** `qwen/qwen3.8-27b:batch`, `qwen/qwen3.8-27b:tee`
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_completion_tokens`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`

## Faithfulness Boundary

Verified offline against the committed DSM-VI-AI shard hashes and the OpenRouter HTTP stub schema; live model generations remain remote and require `OPENROUTER_API_KEY`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3.8-27b', "dense-vl" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen3.8-27b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.
5. Cryptographically verifies SHA-256 `contentHash` and DSM-VI-AI clinical invariants for `dsm6ai:qwen-qwen3-8-27b`, `dsm6ai:qwen-qwen3-8-27b-sp-fabc5c9f`.

## References

- https://openrouter.ai/qwen/qwen3.8-27b
- https://openrouter.ai/models
