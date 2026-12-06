from src.budget_manager import calculate_budget_status

status = calculate_budget_status()

for category, data in status.items():

    print(f"\nCategory: {category}")
    print(f"Budget: ₹{data['Budget']:,.2f}")
    print(f"Spent: ₹{data['Spent']:,.2f}")
    print(f"Remaining: ₹{data['Remaining']:,.2f}")
    print(f"Exceeded: {data['Exceeded']}")