# Shopping Bill Calculator
print("-- Shopping Bill Calculator --")
print("\nPlease enter the details of the items you purchased:\n")

# Enter the details of the items you purchased
item1 = input("Enter the item you purchased: ")
price1 = float(input("Enter the prices of the item: "))
quantity1 = int(input("Enter the quantity of item:"))

item2 = input("Enter the item you purchased: ")
price2 = float(input("Enter the prices of the item: "))
quantity2 = int(input("Enter the quantity of item:"))

item3 = input("Enter the item you purchased: ")
price3 = float(input("Enter the prices of the item: "))
quantity3 = int(input("Enter the quantity of item:"))

# Calculate the total cost of each item and the overall total
total1 = price1 * quantity1
total2 = price2 * quantity2
total3 = price3 * quantity3

# Calculate the subtotal, tax, and total amount
subtotal = total1 + total2 + total3

# Assuming a fixed tax rate of 2%
tax = 2
tax_rate = subtotal * tax / 100

# Calculate the total amount
total = subtotal + tax_rate

# Display the shopping bill
print("\n--- Shopping Bill ---")
print("Items    Price    Quantity    Total")
print(f"{item1}    {price1} rupees    {quantity1}    {total1} rupees")
print(f"{item2}    {price2} rupees    {quantity2}    {total2} rupees")
print(f"{item3}   {price3} rupees    {quantity3}    {total3} rupees")
print("\n----------------------------")
print(f"\nSubtotal: {subtotal} rupees")
print(f"Tax ({tax}%): {tax_rate} rupees")
print("\n-------------------------------")
print(f"Total: {total} rupees")
print("\n====== Thank you for using the Shopping Bill Calculator! ======")
