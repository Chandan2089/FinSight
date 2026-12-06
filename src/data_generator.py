import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

categories = {
    "Food": ["Groceries", "Restaurant", "Cafe", "Food Delivery"],
    "Transport": ["Fuel", "Bus", "Train", "Cab"],
    "Shopping": ["Clothing", "Electronics", "Accessories"],
    "Entertainment": ["Movies", "Games", "Subscriptions"],
    "Bills": ["Electricity", "Water", "Internet", "Mobile Recharge"],
    "Health": ["Medicine", "Doctor", "Gym"],
    "Education": ["Books", "Courses", "Stationery"],
    "Salary": ["Monthly Salary"],
    "Freelance": ["Freelance Payment"],
    "Investment": ["Investment Returns"]
}

payment_methods = ["UPI", "Cash", "Credit Card", "Debit Card", "Net Banking"]

transaction_types = ["Income", "Expense"]

def generate_transaction(transaction_id, date):

    transaction_type = random.choice(transaction_types)

    if transaction_type == "Income":
        category = random.choice(["Salary", "Freelance", "Investment"])
    else:
        category = random.choice([
            "Food", "Transport", "Shopping", "Entertainment",
            "Bills", "Health", "Education"
        ])

    description = random.choice(categories[category])

    payment_method = random.choice(payment_methods)

    if transaction_type == "Income":
        amount = round(random.uniform(5000, 50000), 2)
    else:
        amount = round(random.uniform(50, 5000), 2)

    transaction = {
        "Transaction_ID": transaction_id,
        "Date": date,
        "Description": description,
        "Category": category,
        "Type": transaction_type,
        "Amount": amount,
        "Payment_Method": payment_method
    }

    return transaction


def generate_dataset(number_of_transactions=1500):

    transactions = []

    end_date = datetime.today()
    start_date = end_date - timedelta(days=365)

    for i in range(number_of_transactions):

        random_days = random.randint(0, 365)
        transaction_date = start_date + timedelta(days=random_days)

        transaction_id = f"TXN{i + 1001}"

        transaction = generate_transaction(
            transaction_id,
            transaction_date.strftime("%Y-%m-%d")
        )

        transactions.append(transaction)

    return pd.DataFrame(transactions)


def save_dataset():

    df = generate_dataset()

    df.to_csv("data/transactions.csv", index=False)

    print("Dataset generated successfully!")
    print(f"Total transactions: {len(df)}")
    print("\nFirst 5 transactions:")
    print(df.head())


if __name__ == "__main__":
    save_dataset()


