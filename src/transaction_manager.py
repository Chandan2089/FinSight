import pandas as pd


def load_transactions():

    try:
        df = pd.read_csv("data/transactions.csv")
        return df

    except FileNotFoundError:
        print("Transaction file not found!")
        return pd.DataFrame()


def add_transaction(date, description, category, transaction_type, amount, payment_method):

    df = load_transactions()

    new_id = f"TXN{int(df['Transaction_ID'].str[3:].astype(int).max()) + 1}"

    new_transaction = {
        "Transaction_ID": new_id,
        "Date": date,
        "Description": description,
        "Category": category,
        "Type": transaction_type,
        "Amount": amount,
        "Payment_Method": payment_method
    }

    df = pd.concat([df, pd.DataFrame([new_transaction])], ignore_index=True)

    df.to_csv("data/transactions.csv", index=False)

    print("Transaction added successfully!")
    print("Transaction ID:", new_id)


def view_transactions():

    df = load_transactions()

    if df.empty:
        print("No transactions found!")
    else:
        print(df.to_string(index=False))


def search_transaction(transaction_id):

    df = load_transactions()

    result = df[df["Transaction_ID"] == transaction_id]

    if result.empty:
        print("Transaction not found!")
    else:
        print(result.to_string(index=False))


def update_transaction(transaction_id, new_date, new_description,
                       new_category, new_type, new_amount, new_payment_method):

    df = load_transactions()

    if transaction_id in df["Transaction_ID"].values:

        df.loc[df["Transaction_ID"] == transaction_id, "Date"] = new_date
        df.loc[df["Transaction_ID"] == transaction_id, "Description"] = new_description
        df.loc[df["Transaction_ID"] == transaction_id, "Category"] = new_category
        df.loc[df["Transaction_ID"] == transaction_id, "Type"] = new_type
        df.loc[df["Transaction_ID"] == transaction_id, "Amount"] = new_amount
        df.loc[df["Transaction_ID"] == transaction_id, "Payment_Method"] = new_payment_method

        df.to_csv("data/transactions.csv", index=False)

        print("Transaction updated successfully!")
        return True

    else:
        print("Transaction not found!")
        return False


def delete_transaction(transaction_id):

    df = load_transactions()

    if transaction_id in df["Transaction_ID"].values:

        df = df[df["Transaction_ID"] != transaction_id]

        df.to_csv("data/transactions.csv", index=False)

        print("Transaction deleted successfully!")
        return True

    else:
        print("Transaction not found!")
        return False

