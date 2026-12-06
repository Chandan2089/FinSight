import pandas as pd
from datetime import datetime
from src.transaction_manager import load_transactions

import json

BUDGET_FILE = "config/budgets.json"


def load_budgets():

    with open(BUDGET_FILE, "r") as file:
        budgets = json.load(file)

    return budgets


def save_budgets(budgets):

    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)

    print("Budgets saved successfully!")


def update_budget(category, amount):

    budgets = load_budgets()

    budgets[category] = amount

    save_budgets(budgets)

    return True


def calculate_category_spending():

    df = load_transactions()

    df["Date"] = pd.to_datetime(df["Date"])

    current_month = datetime.now().month
    current_year = datetime.now().year

    df = df[
        (df["Date"].dt.month == current_month) &
        (df["Date"].dt.year == current_year) &
        (df["Type"] == "Expense")
    ]

    spending = df.groupby("Category")["Amount"].sum()

    return spending.to_dict()


def calculate_budget_status():

    budgets = load_budgets()
    spending = calculate_category_spending()

    budget_status = {}

    for category, budget in budgets.items():

        spent = spending.get(category, 0)

        remaining = budget - spent

        budget_status[category] = {
            "Budget": budget,
            "Spent": spent,
            "Remaining": remaining,
            "Exceeded": spent > budget
        }

    return budget_status