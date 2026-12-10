from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


XP_NAVY = "111827"
XP_YELLOW = "FFCC00"
XP_LIGHT = "F4F6F8"
XP_MUTED = "64748B"


ROOT = Path(__file__).parents[1]
OUTPUTS = ROOT / "outputs"


def set_cell_shading(cell, fill):
    properties = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    properties.append(shading)


def setup_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(9.5)
    normal.font.color.rgb = RGBColor.from_string(XP_NAVY)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.04
    for name in ("Title", "Heading 1", "Heading 2"):
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.color.rgb = RGBColor.from_string(XP_NAVY)
    doc.styles["Title"].font.size = Pt(17)
    doc.styles["Heading 1"].font.size = Pt(11.5)
    doc.styles["Heading 1"].font.bold = True
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(8)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(3)
    doc.styles["Heading 2"].font.size = Pt(10)


def add_brand_header(doc, title, subtitle):
    header = doc.sections[0].header
    table = header.add_table(rows=1, cols=2, width=Inches(7.2))
    table.columns[0].width = Inches(0.72)
    table.columns[1].width = Inches(6.48)
    mark = table.cell(0, 0)
    set_cell_shading(mark, XP_YELLOW)
    mark.vertical_alignment = 1
    p = mark.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("XP")
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(18)
    run.font.color.rgb = RGBColor.from_string(XP_NAVY)
    info = table.cell(0, 1)
    p = info.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(title.upper())
    run.bold = True
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor.from_string(XP_NAVY)
    p = info.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(subtitle)
    run.font.name = "Arial"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(XP_MUTED)


def add_metadata_table(doc, values):
    table = doc.add_table(rows=1, cols=len(values))
    table.autofit = True
    for cell, (label, value) in zip(table.rows[0].cells, values):
        set_cell_shading(cell, XP_LIGHT)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        label_run = p.add_run(f"{label.upper()}\n")
        label_run.bold = True
        label_run.font.size = Pt(7)
        label_run.font.color.rgb = RGBColor.from_string(XP_MUTED)
        value_run = p.add_run(value)
        value_run.bold = True
        value_run.font.size = Pt(9)
        value_run.font.color.rgb = RGBColor.from_string(XP_NAVY)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_callout(doc, text):
    table = doc.add_table(rows=1, cols=1)
    cell = table.cell(0, 0)
    set_cell_shading(cell, "FFF4BF")
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor.from_string(XP_NAVY)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_footer(doc, text):
    footer = doc.sections[0].footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(XP_MUTED)


def create_letter():
    doc = Document()
    setup_document(doc)
    add_brand_header(doc, "Relatório mensal de investimentos", "Evidence-first advisor copilot")
    doc.add_paragraph(style="Title").add_run("Relatório mensal de investimentos")
    add_metadata_table(doc, [("Cliente", "Albert da Silva"), ("Referência", "7 mai 2025"), ("Perfil", "Moderado")])
    doc.add_paragraph("Prezado Albert,")
    doc.add_paragraph(
        "Este é o seu acompanhamento mensal de investimentos. Nosso objetivo é conectar o desempenho observado da carteira ao seu perfil moderado, aos seus objetivos de médio e longo prazo e ao cenário econômico, sempre com revisão do seu assessor antes de qualquer decisão."
    )
    doc.add_heading("Desempenho observado", level=1)
    doc.add_paragraph(
        "Nos dados disponíveis, foi possível comparar os preços de quatro ações da sua carteira usando as quantidades informadas no retrato patrimonial. Essa comparação é uma proxy de impacto de preço, e não a rentabilidade oficial da carteira: não temos o histórico completo de aportes, resgates, dividendos, taxas nem datas comparáveis para todos os investimentos."
    )
    doc.add_paragraph(
        "Nesse recorte, o impacto estimado foi de R$ 1.925,97, antes de custos e proventos. HAPV3 e LREN3 contribuíram positivamente, enquanto MRFG3 teve contribuição negativa; ARZZ3 ficou praticamente estável. Fundos e renda fixa não foram incluídos nessa proxy mensal por falta de valores de cota e datas comparáveis ao período."
    )
    doc.add_heading("Cenário econômico", level=1)
    doc.add_paragraph(
        "O material de research utilizado projeta inflação ainda pressionada, Selic elevada e desaceleração do crescimento brasileiro em 2025. Para uma carteira moderada, esse cenário reforça a importância de acompanhar a qualidade de crédito, a liquidez e o papel de cada investimento na diversificação, sem transformar uma oscilação de curto prazo em uma decisão impulsiva."
    )
    doc.add_heading("Pontos para nossa próxima revisão", level=1)
    doc.add_paragraph(
        "Antes de propor qualquer movimentação, precisamos atualizar as informações de alguns investimentos. As cotas dos fundos aparecem com datas de abril de 2024, embora o retrato da carteira seja de maio de 2025. Também consta um CDB com vencimento em setembro de 2024. Esses pontos devem ser reconciliados no sistema antes de uma recomendação."
    )
    doc.add_paragraph(
        "Como não foi fornecida uma recomendação atribuível de research para cada ativo, esta carta não transforma o movimento de preços em uma ordem de compra ou venda. A sugestão é revisar os dados, confirmar a aderência ao seu perfil moderado e avaliar a diversificação com o seu assessor. O próximo passo deve considerar seus objetivos, horizonte e necessidade de liquidez."
    )
    doc.add_paragraph("Seguimos à disposição para revisar esses pontos juntos.")
    doc.add_paragraph("Atenciosamente,\nAntonio Bicudo")
    add_footer(doc, "Material informativo sujeito à revisão do assessor. Não constitui ordem automática de investimento.")
    doc.save(OUTPUTS / "monthly_letter.docx")


def create_report():
    doc = Document()
    setup_document(doc)
    add_brand_header(doc, "Technical report", "AI financial advisor proof of concept")
    doc.add_paragraph("Technical report — AI financial advisor POC", style="Title")
    add_metadata_table(doc, [("Case", "Enter AI Deployment"), ("Data", "7 May 2025"), ("Status", "Advisor review")])
    add_callout(doc, "Core outcome: auditable calculations first, optional AI for interpretation and communication.")
    doc.add_heading("Scope and main issues", level=1)
    doc.add_paragraph(
        "The original workflow is useful as a communication baseline, but it treats heterogeneous inputs as if they had the same reliability. The portfolio snapshot contains stale fund valuation dates, a fixed-income maturity date earlier than the snapshot date, and no complete monthly cash-flow or dividend history. The supplied CSV contains comparable prices only; it cannot establish a total portfolio return. Recommendations also need an attributable research signal and suitability checks instead of being inferred from price movement alone."
    )
    doc.add_heading("Approach and rationale", level=1)
    doc.add_paragraph(
        "The implementation uses a hybrid workflow. Deterministic code handles parsing of known structured data, decimal arithmetic, coverage checks, allocation and maturity warnings, constant-quantity price-impact diagnostics, concentration limits, and recommendation gates. A provider-agnostic extraction contract is available for semi-structured text or PDFs. It requires provenance, confidence, missing fields, and ambiguities before the data can enter calculations."
    )
    doc.add_paragraph(
        "The language-model boundary receives only a validated evidence pack. Its role is to interpret supplied research and draft a concise Portuguese client letter. It is not allowed to invent numbers, dates, assets, forecasts, or trades. A deterministic template controls the layout, disclaimer, advisor signature, and two-page constraint. Advisor review remains mandatory."
    )
    doc.add_heading("Current result", level=1)
    doc.add_paragraph(
        "For the four equity positions with prices and quantities, the system produces a constant-quantity price-impact proxy. It reports the proxy as such and excludes funds and fixed income when comparable monthly valuations are unavailable. With no attributable research signals in the supplied materials, the recommendation engine returns hold or review rather than fabricating buy/sell actions."
    )
    doc.add_heading("One-month evolution plan", level=1)
    for item in [
        "Connect approved portfolio and research sources, with schema versioning and reconciliation against the advisor's system of record.",
        "Add valuation history, cash-flow and dividend treatment, benchmark comparison, and a reproducible total-return calculation.",
        "Evaluate extraction accuracy on representative PDFs and add human review queues for low-confidence fields.",
        "Add offline prompt evaluations for factuality, suitability, tone, page length, audit logs, and production monitoring.",
        "Measure advisor time saved, review rate, correction rate, client engagement, NPS, and share-of-wallet impact before scaling.",
    ]:
        doc.add_paragraph(item, style="List Number")
    add_footer(doc, "Enter AI Deployment case — technical report")
    doc.save(OUTPUTS / "technical_report.docx")


if __name__ == "__main__":
    OUTPUTS.mkdir(exist_ok=True)
    create_letter()
    create_report()
