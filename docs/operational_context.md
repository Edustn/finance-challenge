# Operational context from advisor interviews

This document records supplementary context from four WhatsApp audio recordings
transcribed with Descript on 2026-12-03. It is not part of the official challenge
requirements and must not override the README or the source files in the Enter Drive
folder.

## Reported operating context

- Advisors reportedly review client portfolios either every two weeks or monthly.
- The review considers portfolio performance, the client's objectives, investment
  horizon, and the macroeconomic environment.
- The reported information flow is XP -> investment office -> advisor -> client.
- XP is described as providing institutional guidance, product information, rates, and
  tools to investment offices and advisors.
- A tool called Hub is reportedly used by advisors and contains product rates.
- Some product calculators and credit analyses are reportedly already automated.
- Some macroeconomic predictions and product-specific operational processes are
  reportedly still performed manually.

## What this changes for our case

The solution should demonstrate incremental value over existing calculators and tools.
The strongest fit remains an advisor-facing workflow that validates portfolio data,
interprets approved research, prepares a client-facing explanation, and keeps the
advisor in the review loop. This supports the official challenge objective without
assuming access to internal XP systems or APIs.

## Unverified hypotheses, not requirements

- The exact fields, APIs, and permissions available in Hub are unknown.
- The reported lack of an API for a boleto-related process is specific to the account
  described and must not be generalized to XP or the market.
- CNAB 240 and a banking VAN are different concepts; the recording does not identify
  the institution, system, or integration scope precisely.
- The recordings are incomplete: Descript returned no text for some intervals and the
  speaker labels are automatic.

## Validation questions for a later product phase

1. Which portfolio, client-goal, and research fields are available through approved
   sources?
2. Does Hub expose an authorized API or export for the required fields?
3. How long does a monthly portfolio review take today, and which steps consume most
   advisor time?
4. Which outputs require advisor approval before being shown to a client?
5. Which existing tools already cover calculations, alerts, or report generation?

## Source handling

The original audio and transcription package remains outside this repository. This
summary is intentionally separated from official inputs and is used only to inform
product assumptions and future validation work.
