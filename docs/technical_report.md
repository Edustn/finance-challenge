# Technical report — AI financial advisor POC

## Scope and main issues

The original workflow is useful as a communication baseline, but it treats heterogeneous
inputs as if they had the same reliability. The portfolio snapshot contains stale fund
valuation dates, a fixed-income maturity date earlier than the snapshot date, and no
complete monthly cash-flow or dividend history. The supplied CSV contains comparable
prices only; it cannot establish a total portfolio return. Recommendations also need an
attributable research signal and suitability checks instead of being inferred from price
movement alone.

## Approach and rationale

The implementation uses a hybrid workflow. Deterministic code handles parsing of known
structured data, decimal arithmetic, coverage checks, allocation and maturity warnings,
constant-quantity price-impact diagnostics, concentration limits, and recommendation
gates. A provider-agnostic extraction contract is available for semi-structured text or
PDFs. It requires provenance, confidence, missing fields, and ambiguities before the
data can enter calculations.

The language-model boundary receives only a validated evidence pack. Its role is to
interpret supplied research and draft a concise Portuguese client letter. It is not
allowed to invent numbers, dates, assets, forecasts, or trades. A deterministic template
controls the layout, disclaimer, advisor signature, and two-page constraint. Advisor
review remains mandatory.

This approach was selected because it combines scalability across messy document formats
with financial traceability. It also keeps the core workflow testable without an API key;
the model adapter can be replaced by OpenAI or another provider later.

## Current result

For the four equity positions with prices and quantities, the system produces a
constant-quantity price-impact proxy. It reports the proxy as such and excludes funds and
fixed income when comparable monthly valuations are unavailable. With no attributable
research signals in the supplied materials, the recommendation engine returns hold or
review rather than fabricating buy/sell actions.

## One-month evolution plan

1. Connect approved portfolio and research sources, with schema versioning and automated
   reconciliation against the advisor's system of record.
2. Add daily or month-end valuation history, cash-flow and dividend treatment, benchmark
   comparison, and a reproducible total-return calculation.
3. Evaluate extraction accuracy on representative PDFs and add human review queues for
   low-confidence fields.
4. Add offline prompt evaluations for factuality, suitability, tone, and page length,
   plus audit logs and production monitoring.
5. Measure advisor time saved, review rate, correction rate, client engagement, NPS, and
   share-of-wallet impact before scaling.
