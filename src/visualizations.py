import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

from src.analytics import (
    monthly_summary,
    category_expense_summary,
    payment_method_summary,
    calculate_financial_summary
)


def monthly_income_expense_chart():

    monthly_data = monthly_summary()

    monthly_data[["Income", "Expense"]].plot(
        kind="bar",
        figsize=(12, 6)
    )

    plt.title("Monthly Income vs Expenses")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


def category_expense_chart():

    category_data = category_expense_summary()

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=category_data.values,
        y=category_data.index
    )

    plt.title("Category-wise Expenses")
    plt.xlabel("Amount (₹)")
    plt.ylabel("Category")

    plt.tight_layout()

    plt.show()


def payment_method_chart():

    payment_data = payment_method_summary()

    plt.figure(figsize=(8, 8))

    plt.pie(
        payment_data.values,
        labels=payment_data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Expense Distribution by Payment Method")

    plt.tight_layout()

    plt.show()


def monthly_savings_chart():

    monthly_data = monthly_summary()

    plt.figure(figsize=(12, 6))

    sns.lineplot(
        x=monthly_data.index.astype(str),
        y=monthly_data["Savings"],
        marker="o"
    )

    plt.title("Monthly Savings Trend")
    plt.xlabel("Month")
    plt.ylabel("Savings (₹)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


def expense_heatmap(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    df = df.copy()

    df = df[df["Type"] == "Expense"]

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.strftime("%Y-%m")

    pivot_data = df.pivot_table(
        index="Category",
        columns="Month",
        values="Amount",
        aggfunc="sum",
        fill_value=0
    )

    if pivot_data.empty:
        return None

    # Create Figure

    fig, ax = plt.subplots(figsize=(14, 7))

    fig.patch.set_facecolor("#0B0F14")
    ax.set_facecolor("#141A23")

    # Orange Colour Gradient

    orange_cmap = sns.color_palette(
        ["#171A20", "#49301F", "#A94C1B", "#F97316", "#FDBA74"],
        as_cmap=True
    )

    # Create Heatmap

    heatmap = sns.heatmap(
        pivot_data,
        annot=True,
        fmt=".0f",
        cmap=orange_cmap,
        linewidths=0.5,
        linecolor="#343A43",
        annot_kws={"color": "#F1F5F9", "fontsize": 9},
        cbar_kws={"label": "Expense Amount (₹)"},
        ax=ax
    )

    # Chart Title and Labels

    ax.set_title(
        "Monthly Category-wise Expense Heatmap",
        color="#F1F5F9",
        fontsize=15,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel("Month", color="#CBD5E1", fontsize=11, labelpad=10)

    ax.set_ylabel("Category", color="#CBD5E1", fontsize=11, labelpad=10)

    # Axis Styling

    ax.tick_params(axis="x", colors="#CBD5E1", rotation=45)

    ax.tick_params(axis="y", colors="#CBD5E1", rotation=0)

    # Colour Bar Styling

    colorbar = heatmap.collections[0].colorbar

    colorbar.ax.tick_params(colors="#CBD5E1")

    colorbar.set_label(
        "Expense Amount (₹)",
        color="#CBD5E1"
    )

    colorbar.outline.set_edgecolor("#343A43")

    # Final Layout

    fig.tight_layout()

    return fig


def financial_summary_chart():

    summary = calculate_financial_summary()

    labels = ["Income", "Expenses", "Savings"]

    values = [
        summary["Total Income"],
        summary["Total Expenses"],
        summary["Total Savings"]
    ]

    plt.figure(figsize=(9, 6))

    plt.bar(labels, values)

    plt.title("Overall Financial Summary")
    plt.xlabel("Financial Metrics")
    plt.ylabel("Amount (₹)")

    plt.tight_layout()

    plt.show()

