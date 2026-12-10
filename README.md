# Finance Challenge — Evidence-First Advisor Copilot

Proof of concept for a reliable monthly investment letter for XP advisors. The system
combines deterministic financial controls with optional AI interpretation and keeps the
advisor in the approval loop.

## Architecture

```mermaid
flowchart TD
    A[Portfolio, risk, macro and research files] --> B[Generic extraction adapter]
    B --> C[FinancialExtraction schema]
    C --> D{Deterministic validation}
    D -->|Missing, stale or ambiguous| E[Advisor review queue]
    D -->|Validated evidence| F[Calculations and coverage]
    F --> G[Suitability and concentration rules]
    G --> H[Hold, review, buy or sell gates]
    F --> I[Evidence pack]
    H --> I
    I --> J[Optional OpenAI/model adapter]
    J --> K[Portuguese letter template]
    K --> L[Identity, factuality and layout validation]
    L --> M[DOCX/PDF draft for advisor approval]
```

### Design decisions

- Python is authoritative for parsing known structured data, arithmetic, coverage,
  suitability and recommendation gates.
- AI is optional and is used to interpret semi-structured documents and draft natural
  language from a validated evidence pack.
- Rivet visualizes the AI-oriented workflow; it does not replace the tested Python
  controls.
- No client-facing letter or trade order is produced without advisor review.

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
workflow/                revised Rivet workflow
scripts/                 case runner, local API and document generation
outputs/                 generated monthly letter and technical report
docs/                    architecture, challenge answers and operating context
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
PYTHONPATH=src python -m unittest discover -s tests -v
```

Run the supplied Albert case:

```bash
PYTHONPATH=src python scripts/run_case.py
```

The deterministic case processes four equity positions, reports a constant-quantity
price-impact proxy of approximately **R$ 1,925.97**, and returns conservative `hold`
recommendations because no attributable research signals are supplied.

Generate the documents:

```bash
PYTHONPATH=src python scripts/create_deliverables.py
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

## Delivering the case

The repository is the source-of-truth delivery package. Share the GitHub repository and,
if requested by Enter, attach these generated artifacts:

- `workflow/revised_workflow.rivet-project` — revised visual workflow;
- `outputs/monthly_letter.pdf` — Portuguese monthly letter;
- `outputs/technical_report.pdf` — technical report and evolution plan;
- `docs/challenge_answers.md` — explicit answers to the challenge requirements.

Never commit `.env`, API keys or other credentials. The model adapter is optional, so the
deterministic pipeline and automated tests run without an API key.

## Further documentation

- [Challenge answers](docs/challenge_answers.md)
- [Workflow and control boundaries](docs/workflow.md)
- [Technical report](docs/technical_report.md)
- [Operational context](docs/operational_context.md)
