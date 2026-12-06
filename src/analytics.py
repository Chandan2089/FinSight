import pandas as pd

def calculate_financial_summary(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    total_income = df[df["Type"] == "Income"]["Amount"].sum()

    total_expenses = df[df["Type"] == "Expense"]["Amount"].sum()

    total_savings = total_income - total_expenses

    if total_income > 0:
        savings_rate = (total_savings / total_income) * 100
    else:
        savings_rate = 0

    summary = {
        "Total Income": total_income,
        "Total Expenses": total_expenses,
        "Total Savings": total_savings,
        "Savings Rate": savings_rate
    }

    return summary


def monthly_summary():

    df = pd.read_csv("data/transactions.csv")

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.to_period("M")

    monthly_data = df.groupby(
        ["Month", "Type"]
    )["Amount"].sum().unstack(fill_value=0)

    monthly_data["Savings"] = (
        monthly_data.get("Income", 0)
        - monthly_data.get("Expense", 0)
    )

    return monthly_data


def category_expense_summary():

    df = pd.read_csv("data/transactions.csv")

    expenses = df[df["Type"] == "Expense"]

    category_data = expenses.groupby("Category")["Amount"].sum()

    category_data = category_data.sort_values(ascending=False)

    return category_data


def category_spending_percentage(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    expenses = df[df["Type"] == "Expense"]

    category_data = expenses.groupby("Category")["Amount"].sum()

    total_expenses = category_data.sum()

    if total_expenses == 0:
        return category_data

    percentage = (category_data / total_expenses) * 100

    return percentage


def payment_method_summary(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    df = df.copy()

    expenses = df[df["Type"] == "Expense"]

    payment_summary = expenses.groupby("Payment_Method")["Amount"].sum()

    return payment_summary


def expense_extremes(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    expenses = df[df["Type"] == "Expense"]

    if expenses.empty:
        return None, None

    highest_expense = expenses.loc[expenses["Amount"].idxmax()]

    lowest_expense = expenses.loc[expenses["Amount"].idxmin()]

    return highest_expense, lowest_expense


def monthly_savings_trend(df=None):

    if df is None:
        df = pd.read_csv("data/transactions.csv")

    df = df.copy()

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.to_period("M")

    monthly_data = (
        df.groupby(["Month", "Type"])["Amount"]
        .sum()
        .unstack(fill_value=0)
    )

    # Ensure both columns exist

    monthly_data = monthly_data.reindex(
        columns=["Income", "Expense"],
        fill_value=0
    )

    # Calculate Savings

    monthly_data["Savings"] = (
        monthly_data["Income"] - monthly_data["Expense"]
    )

    monthly_data = monthly_data.reset_index()

    monthly_data["Month"] = monthly_data["Month"].astype(str)

    return monthly_data[
        ["Month", "Income", "Expense", "Savings"]
    ]