import pandas as pd

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from datetime import datetime
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics import renderPDF

from sympy import content

def generate_financial_report(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    total_income = df[df["Type"] == "Income"]["Amount"].sum()

    total_expenses = df[df["Type"] == "Expense"]["Amount"].sum()

    net_savings = total_income - total_expenses

    if total_income > 0:
        savings_rate = (net_savings / total_income) * 100
    else:
        savings_rate = 0

    category_expenses = (
        df[df["Type"] == "Expense"]
        .groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    return total_income, total_expenses, net_savings, savings_rate, category_expenses


def create_pdf_report(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    total_income, total_expenses, net_savings, savings_rate, category_expenses = generate_financial_report(df)

    # Calculate Reporting Period
    dates = pd.to_datetime(df["Date"], errors="coerce").dropna()

    if not dates.empty:
        start_date = dates.min().strftime("%d %b %Y")
        end_date = dates.max().strftime("%d %b %Y")
        reporting_period = f"{start_date} - {end_date}"
    else:
        reporting_period = "No transaction dates available"

    # Create PDF
    pdf = SimpleDocTemplate("reports/FinSight_Financial_Report.pdf")

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "FinSightTitle",
        parent=styles["Title"],
        fontSize=24,
        textColor=colors.HexColor("#00D09C"),
        alignment=1,
        spaceAfter=10
    )

    content = []

    # Report Title
    title = Paragraph("FinSight", title_style)

    content.append(title)
    content.append(Spacer(1, 10))

    # Report Generation Date
    report_date = datetime.now().strftime("%d %B %Y")

    date_text = Paragraph(
        f"Generated on: {report_date}",
        styles["Normal"]
    )

    content.append(date_text)
    content.append(Spacer(1, 20))

    period_text = Paragraph(
        f"Reporting Period: {reporting_period}",
        styles["Normal"]
    )

    content.append(period_text)
    content.append(Spacer(1, 20))

    # Report Filters Summary

    if not df.empty:

        transaction_types = ", ".join(sorted(df["Type"].dropna().unique()))

        categories = ", ".join(sorted(df["Category"].dropna().unique()))

    else:
        transaction_types = "No transactions"
        categories = "No categories"

    filter_text = Paragraph(
        f"<b>Transaction Types:</b> {transaction_types}<br/>"
        f"<b>Categories Included:</b> {categories}",
        styles["Normal"]
    )

    content.append(filter_text)
    content.append(Spacer(1, 20))

    # Financial Summary
    summary_data = [
        ["Financial Metric", "Amount"],
        ["Total Income", f"Rs. {total_income:,.2f}"],
        ["Total Expenses", f"Rs. {total_expenses:,.2f}"],
        ["Net Savings", f"Rs. {net_savings:,.2f}"],
        ["Savings Rate", f"{savings_rate:.2f}%"]
    ]

    summary_table = Table(summary_data)

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#141A23")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#00D09C")),

        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F1F5F9")),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#1E293B")),

        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),

        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
        ("PADDING", (0, 0), (-1, -1), 10),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))

    content.append(summary_table)
    content.append(Spacer(1, 25))

        # Financial Overview Chart

    content.append(
        Paragraph("Financial Overview", styles["Heading2"])
    )

    content.append(Spacer(1, 10))

    drawing = Drawing(450, 220)

    chart = VerticalBarChart()

    chart.x = 40
    chart.y = 30
    chart.height = 150
    chart.width = 360

    chart.data = [[
        total_income,
        total_expenses,
        net_savings
    ]]

    chart.categoryAxis.categoryNames = [
        "Income",
        "Expenses",
        "Net Savings"
    ]

    chart.categoryAxis.labels.fontSize = 9

    chart.valueAxis.labels.fontSize = 8

    chart.bars[0].fillColor = colors.HexColor("#00D09C")

    drawing.add(chart)

    content.append(drawing)

    content.append(Spacer(1, 25))

    # Category-wise Expenses
    content.append(Paragraph("Category-wise Expenses", styles["Heading2"]))
    content.append(Spacer(1, 10))

    category_data = [["Category", "Total Expense"]]

    for _, row in category_expenses.iterrows():
        category_data.append([
            row["Category"],
            f"Rs. {row['Amount']:,.2f}"
        ])

    category_table = Table(category_data)

    category_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#141A23")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#00D09C")),

        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F1F5F9")),
        ("TEXTCOLOR", (0, 1), (-1, -1), colors.HexColor("#1E293B")),

        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),

        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
        ("PADDING", (0, 0), (-1, -1), 10),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))

    content.append(category_table)

    # Generate PDF
    pdf.build(content)

    return "reports/FinSight_Financial_Report.pdf"