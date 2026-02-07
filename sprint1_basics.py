
# 1. Initialize the accumulator
total_revenue = 0

sales_data = [
    {"Product":"Keyboard", "Quantity":2 ,"Price":800 },
    {"Product": "Mouse", "Quantity": 5, "Price": 450},
    {"Product": "Monitor","Quantity": 0,"Price": 12000}
]

# 2. Loop through each dictionary in the list
for transaction in sales_data:
    # 3. The Logic Filter (Data Validation)
    # Check if BOTH Quantity AND Price are valid (greater than 0)
    if transaction["Quantity"] > 0 and transaction["Price"] > 0:

        # Calculate cost for this specific item and add it to main bucket
        total_revenue += transaction["Quantity"] * transaction["Price"]
    else:
        # 4. Handle the "Bad" Data
        print(f"Skipping invalid data for {transaction['Product']}")

# 5. Print the final result(outside loop)
print(f"Total Revenue: {total_revenue}")
