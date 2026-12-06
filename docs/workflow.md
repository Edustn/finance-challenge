# Revised workflow

The workflow is provider-agnostic and can run as code, Rivet nodes, or a combination
of both.

The repository includes `workflow/revised_workflow.rivet-project` as a visual companion
to the Python implementation. It preserves the original graph's file-reading and prompt
stages while strengthening the final letter prompt with provenance, limitation, and
advisor-review rules. The financial calculations and recommendation gates remain in the
tested Python modules rather than being duplicated as fragile prompt logic.

```mermaid
flowchart TD
  A[Portfolio, risk, research and macro files] --> B[Generic extraction adapter]
  B --> C[FinancialExtraction schema]
  C --> D{Deterministic validation}
  D -->|missing, stale or ambiguous| E[Advisor review queue]
  D -->|valid evidence| F[Calculations and coverage]
  F --> G[Suitability and concentration rules]
  G --> H[Recommendation gates]
  F --> I[Evidence pack]
  H --> I
  I --> J[Optional language-model adapter]
  J --> K[Programmatic letter template]
  K --> L[Final validation and advisor approval]
```

## Control boundaries

- Extraction may interpret messy documents, but every value must retain provenance and
  confidence.
- Deterministic validation blocks unsupported values from entering calculations.
- The recommendation engine cannot infer buy/sell actions from price movement alone.
- The language model receives only the validated evidence pack and writes in Portuguese.
- The template controls layout and includes the advisor-review disclaimer.
- No client-facing message is sent without advisor approval.
