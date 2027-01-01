print("\n=== Expense Logger ===")

total = 0

expense_name = input("Enter the name of the expense: ")

try:
    expense_amount = float(input("Enter the amount of the expense: "))

    if expense_amount < 0:
        print("Invalid amount. Please enter a positive number.")

    else:
        total += expense_amount

        with open("expenses.txt", "a") as file:
            file.write(f"{expense_name}: {expense_amount:.2f}\n")

        print(f"Expense logged: {expense_name} -> Rs.{expense_amount:.2f}")
        print(f"Total expenses so far: Rs.{total:.2f}")

        with open("expenses.txt", "r") as file:
            print("\nLogged Expenses:")
            print(file.read())

except ValueError:
    print("Invalid input. Please enter a numeric amount.")
