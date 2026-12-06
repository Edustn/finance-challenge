"""Programmatic rendering for the client-facing monthly letter."""

from html import escape


def render_letter_html(
    greeting: str,
    body_html: str,
    advisor_name: str,
    reference_date: str,
) -> str:
    """Render a restrained, printable letter shell around model-generated prose."""

    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Carta mensal de investimentos</title>
  <style>
    @page {{ size: A4; margin: 18mm 20mm; }}
    body {{ color: #1f2937; font-family: Arial, sans-serif; font-size: 11pt; line-height: 1.45; }}
    header {{ border-bottom: 2px solid #173b67; margin-bottom: 24px; padding-bottom: 10px; }}
    .brand {{ color: #173b67; font-size: 18pt; font-weight: 700; }}
    .meta {{ color: #64748b; font-size: 9pt; margin-top: 4px; }}
    main {{ min-height: 205mm; }}
    footer {{ border-top: 1px solid #cbd5e1; color: #64748b; font-size: 9pt; padding-top: 8px; }}
  </style>
</head>
<body>
  <header>
    <div class="brand">Relatório mensal de investimentos</div>
    <div class="meta">Data de referência: {escape(reference_date)}</div>
  </header>
  <main>
    <p>{escape(greeting)}</p>
    {body_html}
    <p>Conte comigo para revisarmos os próximos passos da sua carteira.</p>
    <p>Atenciosamente,<br>{escape(advisor_name)}</p>
  </main>
  <footer>Material informativo sujeito à revisão do assessor. Este documento não constitui ordem automática de investimento.</footer>
</body>
</html>
"""
