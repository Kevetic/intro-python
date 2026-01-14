print("=== Monthly Budget Tracker ===\n")

def get_positive_number(prompt_text):
    while True:
        user_input = input(prompt_text)
        try:
            float_value = float(user_input)
            if float_value <= 0:
                print("Please enter a number greater than 0.")
                continue
            else:
                return float_value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

income = get_positive_number("Enter your monthly income: $")
expenses_list = []
total_expenses = 0

while True:
    expense_name = input("Enter an expense name (or type DONE to finish): ")
    if expense_name.upper() == "DONE":
        break
    expense_amount = get_positive_number("Enter the expense amount: $")
    expenses_list.append((expense_name, expense_amount))
    total_expenses += expense_amount

remaining_balance = income - total_expenses
percent_spent = (total_expenses / income) * 100

print("\n=== Monthly Budget Summary ===")
print(f"Income: ${income:.2f}")
print("\nExpenses:")
for expense_name, expense_amount in expenses_list:
    print(f"  {expense_name}: ${expense_amount:.2f}")
print(f"\nTotal Expenses: ${total_expenses:.2f}")
print(f"Remaining Balance: ${remaining_balance:.2f}")
print(f"Percentage Spent: {percent_spent:.2f}%")

if remaining_balance > 0:
    print("\nStatus: Under budget")
elif remaining_balance == 0:
    print("\nStatus: Exactly on budget")
else:
    print("\nStatus: Over budget ")
