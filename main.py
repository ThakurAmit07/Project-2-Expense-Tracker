# ---------------------------------------
# Project 2 - Expense Tracker
# DecodeLabs Python Internship
# ---------------------------------------

total = 0

print("===== Expense Tracker =====")
print("Enter your expenses one by one.")
print("Type 'done' to finish.\n")

while True:
    expense = input("Enter expense: ")

    if expense.lower() == "done":
        break

    try:
        expense = float(expense)

        if expense < 0:
            print("Expense cannot be negative.")
            continue

        total += expense

    except ValueError:
        print("Please enter a valid amount.")

print("\n========== RESULT ==========")
print(f"Total Expense: ₹{total:.2f}")
print("Thank you for using Expense Tracker!")
