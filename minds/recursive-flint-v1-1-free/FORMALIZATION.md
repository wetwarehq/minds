# Recursive: Flint 1.1 (free)

- **Slug:** `recursive-flint-v1-1-free`
- **Model ID:** `recursive/flint-v1.1:free`
- **Provider:** `recursive`
- **Year:** 2026
- **Pseudotype Spike:** `"tiny-active-code"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{recursive/flint-v1.1:free}`$ is the canonical model identifier;
- $`\sigma = \texttt{tiny-active-code}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'recursive/flint-v1.1:free', "tiny-active-code" );
};
```

**Observed capability profile:** Flint 1.1 is an open-weight mixture-of-experts model from Recursive, with about 2.5B active parameters out of 39.8B total, built for coding agents. It improves agentic coding, multi-turn tool use, and...

## OpenRouter Stub

```sh
python3 check.py --mind recursive-flint-v1-1-free
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `recursive/flint-v1.1:free` (canonical slug `recursive/flint-v1.1-20261202`)
- **Modality:** `text->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `logprobs`, `max_tokens`, `reasoning`, `response_format`, `seed`, `stop`, `temperature`, `tools`, `top_logprobs`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `recursive/flint-v1.1:free`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'recursive/flint-v1.1:free', "tiny-active-code" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `recursive/flint-v1.1:free`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/recursive/flint-v1.1:free
- https://openrouter.ai/models
