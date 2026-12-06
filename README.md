# Finance Challenge

Proof of concept for a reliable monthly investment letter for XP advisors.

## Principles

- Deterministic calculations stay in code.
- The system distinguishes price variation from portfolio return.
- Missing dates, cash flows, dividends, and stale valuations are surfaced as limitations.
- AI is used for interpretation and communication, not for inventing financial facts.

## Repository layout

```text
src/finance_challenge/   deterministic financial calculations
tests/                   automated checks
inputs/original/         local copies of challenge inputs; never edit in place
```

The challenge reference date is **2025-05-07**. The original source files are hosted in
the Enter Google Drive folder and are kept separate from generated outputs.

## First slice

The first implementation slice provides transparent price-return calculations for assets
with both an earlier and a current price. It intentionally does not claim to calculate a
client portfolio's monthly return because the supplied data does not include a complete
position history, cash-flow history, dividend history, or aligned valuation dates.

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

## Optional local API for Rivet

The Rivet project is a visual companion. To experiment with a live localhost
connection, start the standard-library API in one terminal:

```bash
PYTHONPATH=src python scripts/local_api.py
```

Then check `http://127.0.0.1:8000/health` and configure Rivet's HTTP request
node to `POST http://127.0.0.1:8000/run-case` with `{}`. The endpoint runs the
deterministic pipeline by default; model calls are opt-in with
`{"use_model": true}` and require the local `OPENAI_API_KEY` environment
variable. The Rivet artifact itself is in `workflow/revised_workflow.rivet-project`.
