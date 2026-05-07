# --- Simple Budget Tracker ---

print("Welcome to your Personal Budget Tool!")

# 1. Get user input (and convert it to a float/decimal number)
income = float(input("Enter your total monthly income: $"))
rent = float(input("Enter your rent/mortgage cost: $"))
food = float(input("Enter your estimated food cost: $"))
other = float(input("Enter other expenses: $"))

# 2. Perform calculations
total_expenses = rent + food + other
savings = income - total_expenses

# 3. Display the results
print("\n--- Financial Summary ---")
print(f"Total Income:   ${income}")
print(f"Total Expenses: ${total_expenses}")
print(f"Total Savings:  ${savings}")

# 4. Use Logic (If/Else) to give advice
if savings > 0:
    print("Great job! You are living within your means.")
elif savings == 0:
    print("You're breaking even. Be careful with unexpected costs!")
else:
    print("Warning: You are spending more than you earn!")

    #