

# Python script to calculate total cost of items and compare with budget

# 1. Define variables for the prices of three items
item1 = float(input("Enter price of item 1: "))
item2 = float(input("Enter price of item 2: "))
item3 = float(input("Enter price of item 3: "))

# 2. Define a variable for the total budget
budget = float(input("Enter your total budget: "))

# 3. Calculate the total cost of the items
total_cost = item1 + item2 + item3

# 4. Compare the total cost with the budget
print("\n------ Summary ------")
print(f"Total cost of items: ${total_cost}")
print(f"Your budget: ${budget}")

# 5. Calculate the difference
if total_cost <= budget:
    remaining = budget - total_cost
    print(f"You are within budget! You have ${remaining} left.")
else:
    extra_needed = total_cost - budget
    print(f"You're over budget! You need ${extra_needed} more.")