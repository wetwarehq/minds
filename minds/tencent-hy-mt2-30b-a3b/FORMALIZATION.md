# Tencent: Hy-MT2-30B-A3B

- **Slug:** `tencent-hy-mt2-30b-a3b`
- **Model ID:** `tencent/hy-mt2-30b-a3b`
- **Provider:** `tencent`
- **Year:** 2026
- **Pseudotype Spike:** `"translation-moe"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{tencent/hy-mt2-30b-a3b}`$ is the canonical model identifier;
- $`\sigma = \texttt{translation-moe}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'tencent/hy-mt2-30b-a3b', "translation-moe" );
};
```

**Observed capability profile:** Hy-MT2-30B-A3B is Tencent's flagship translation model in the Hy-MT2 family. It supports 33 language pairs and five Chinese dialect and minority-language pairs, with workflows for structured, delimiter-based, contextual, glossary-based, and...

## OpenRouter Stub

```sh
python3 check.py --mind tencent-hy-mt2-30b-a3b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `tencent/hy-mt2-30b-a3b` (canonical slug `tencent/hy-mt2-30b-a3b-20260521`)
- **Modality:** `text->text`
- **Context Window:** `8,192` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.07 USD`, completion `0.29 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_completion_tokens`, `max_tokens`, `response_format`, `stop`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `tencent/hy-mt2-30b-a3b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'tencent/hy-mt2-30b-a3b', "translation-moe" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `tencent/hy-mt2-30b-a3b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/tencent/hy-mt2-30b-a3b
- https://openrouter.ai/models
