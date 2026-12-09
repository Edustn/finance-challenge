# Challenge answers

## What problem does the solution address?

It turns portfolio, risk-profile, macroeconomic and research inputs into an
advisor-reviewed monthly client letter. The workflow is designed for heterogeneous
inputs and makes uncertainty visible instead of presenting incomplete data as a
precise portfolio return.

## Which parts are deterministic and which use AI?

Parsing and validation of known structured data, decimal calculations, coverage checks,
maturity warnings, price-impact diagnostics, concentration limits and recommendation
gates are deterministic Python code. An optional language-model adapter can extract
fields from semi-structured documents and draft the Portuguese letter from a validated
evidence pack. The model cannot authorize trades or replace advisor approval.

## How is the portfolio return handled?

The supplied data supports a constant-quantity price-impact proxy for four equity
positions. It does not support a complete total portfolio return because the case lacks
aligned valuation history, cash flows, dividends and comparable monthly valuations for
all asset classes. The output labels the proxy and lists these limitations explicitly.

## What recommendation is produced?

The profile is moderate, but the supplied materials do not provide attributable research
signals for the four equity positions. The recommendation engine therefore returns
`hold`/advisor review rather than fabricating buy or sell decisions from price movement.

## What does the monthly letter contain?

The letter combines the validated performance context, macroeconomic implications,
profile suitability and recommendation status in Brazilian Portuguese. It is constrained
to two pages, includes the advisor-review disclaimer, and is validated for client
identity and unsupported autonomous-order language before rendering.

## Why is the workflow hybrid?

The hybrid design scales to messy PDFs or text without creating a parser for every file,
while keeping financial facts and calculations auditable. The Rivet project visualizes
the AI-oriented stages; the tested Python implementation remains authoritative for
calculations, suitability gates and final validation.

## What remains a limitation or future improvement?

Production use would require approved source integrations, a complete month-end
valuation and cash-flow history, benchmark alignment, extraction evaluations on real
documents, audit logging and advisor feedback metrics. The informal operational context
is treated as non-normative and does not override the official challenge inputs.
