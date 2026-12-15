# Source Grounding & Hallucination Prevention

## Information Classification

Classify every significant claim as one of:

| Label | Meaning |
|---|---|
| `SOURCE_SUPPORTED` | Directly supported by an identified source (filename, page/section). |
| `DERIVED` | Logically derived from source information. |
| `SUPPLEMENTARY` | External/model explanation added for clarity; must be visibly distinguished. |
| `UNVERIFIED` | Cannot currently be verified against provided sources. |
| `UNCERTAIN` | Interpretation is ambiguous in the source. |

## Source Provenance Labels

- `PRIMARY_SOURCE`
- `SECONDARY_SOURCE`
- `PERSONAL_NOTE`
- `EXTERNAL_REFERENCE`
- `MODEL_GENERATED`

## Required Reference Metadata

Retain where available (never fabricate):
- Source filename / identifier
- Page number, chapter, section, or text span

## Unreadable Content Policy

If a page or section cannot be reliably read:
1. Do not reconstruct its contents from assumptions.
2. Do not silently skip it.
3. Mark it `UNREADABLE` or `PARTIALLY_READABLE` with its exact location.
4. Explain its impact on the output and request a clearer source if needed.
