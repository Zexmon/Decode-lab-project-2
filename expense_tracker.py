# ==========================================
# Expense Tracker
# DecodeLabs Project 2
# Developed by: Saksham Singh Kashyap
# ==========================================

expenses = []

print("=" * 40)
print("         EXPENSE TRACKER")
print("=" * 40)

while True:
    print("\nMenu")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spent")
    print("4. Show Average Expense")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        try:
            amount = float(input("Enter expense amount: ₹"))

            if amount < 0:
                print("Expense cannot be negative!")
            else:
                expenses.append(amount)
                print("Expense added successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            print("\nExpense List:")
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. ₹{expense:.2f}")

    elif choice == "3":
        total = sum(expenses)
        print(f"\nTotal Spent: ₹{total:.2f}")

    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses available to calculate average.")
        else:
            average = sum(expenses) / len(expenses)
            print(f"\nAverage Expense: ₹{average:.2f}")

    elif choice == "5":
        print("\nExpense Summary")
        print("-" * 30)
        print(f"Total Expenses Entered: {len(expenses)}")
        print(f"Total Spent: ₹{sum(expenses):.2f}")

        if len(expenses) > 0:
            print(f"Highest Expense: ₹{max(expenses):.2f}")
            print(f"Lowest Expense: ₹{min(expenses):.2f}")
            print(f"Average Expense: ₹{sum(expenses)/len(expenses):.2f}")

        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")