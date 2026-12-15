# Xiaomi: MiMo-V2.6-Flash-MOPD

- **Slug:** `xiaomi-mimo-v2-6-flash-mopd`
- **Model ID:** `xiaomi/mimo-v2.6-flash-mopd`
- **Provider:** `xiaomi`
- **Year:** 2026
- **Pseudotype Spike:** `"multi-teacher"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{xiaomi/mimo-v2.6-flash-mopd}`$ is the canonical model identifier;
- $`\sigma = \texttt{multi-teacher}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+audio+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'xiaomi/mimo-v2.6-flash-mopd', "multi-teacher" );
};
```

**Observed capability profile:** MiMo-V2.6-Flash-MOPD is an updated checkpoint of Xiaomi's MiMo-V2.6-Flash, a Mixture-of-Experts model with 309B total and 15B active parameters, a 1M-token context window, and native multimodal input. It adds a multi-teacher...

## OpenRouter Stub

```sh
python3 check.py --mind xiaomi-mimo-v2-6-flash-mopd
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `xiaomi/mimo-v2.6-flash-mopd` (canonical slug `xiaomi/mimo-v2.6-flash-mopd-20260927`)
- **Modality:** `text+image+audio+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.50 USD`, completion `1.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `xiaomi/mimo-v2.6-flash-mopd`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'xiaomi/mimo-v2.6-flash-mopd', "multi-teacher" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `xiaomi/mimo-v2.6-flash-mopd`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/xiaomi/mimo-v2.6-flash-mopd
- https://openrouter.ai/models
