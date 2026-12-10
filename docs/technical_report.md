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

### Numeric trace from the supplied case

| Asset | Quantity | Previous value | Current value | Change / price return |
| --- | ---: | ---: | ---: | ---: |
| LREN3 | 1,642 | R$ 25.533,10 | R$ 27.815,48 | +R$ 2.282,38 / +8,94% |
| MRFG3 | 1,504 | R$ 18.454,08 | R$ 15.431,04 | −R$ 3.023,04 / −16,38% |
| ARZZ3 | 193 | R$ 10.914,15 | R$ 10.919,94 | +R$ 5,79 / +0,05% |
| HAPV3 | 1,547 | R$ 3.480,75 | R$ 6.141,59 | +R$ 2.660,84 / +76,44% |
| **Total proxy** | **3,886** | **R$ 58.382,08** | **R$ 60.308,05** | **+R$ 1.925,97 / +3,30%*** |

\* This percentage is calculated only over the stock price proxy using the current
quantities. It is not the official total portfolio return because the input does not
contain complete cash flows, dividends, fees, fund valuations, or fixed-income history.

The macro evidence pack uses projected IPCA 2025 of 6.1%, Selic of 15.5%, GDP growth of
2.0%, and USD/BRL of 6.2. These figures provide context only and do not override
suitability, research attribution, or advisor review.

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
