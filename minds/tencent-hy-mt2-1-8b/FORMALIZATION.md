# Tencent: Hy-MT2-1.8B

- **Slug:** `tencent-hy-mt2-1-8b`
- **Model ID:** `tencent/hy-mt2-1.8b`
- **Provider:** `tencent`
- **Year:** 2026
- **Pseudotype Spike:** `"translation"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{tencent/hy-mt2-1.8b}`$ is the canonical model identifier;
- $`\sigma = \texttt{translation}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'tencent/hy-mt2-1.8b', "translation" );
};
```

**Observed capability profile:** Hy-MT2-1.8B is a compact 1.8B-parameter translation model from Tencent. It supports 33 language pairs and five Chinese dialect and minority-language pairs, with workflows for structured, delimiter-based, contextual, glossary-based, and style-guided...

## OpenRouter Stub

```sh
python3 check.py --mind tencent-hy-mt2-1-8b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `tencent/hy-mt2-1.8b` (canonical slug `tencent/hy-mt2-1.8b-20260521`)
- **Modality:** `text->text`
- **Context Window:** `8,192` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `0.18 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_completion_tokens`, `max_tokens`, `stop`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `tencent/hy-mt2-1.8b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'tencent/hy-mt2-1.8b', "translation" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `tencent/hy-mt2-1.8b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/tencent/hy-mt2-1.8b
- https://openrouter.ai/models
