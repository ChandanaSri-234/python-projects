# Number Comparator
print("\n=== Number Comparator ===")
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Compare the two numbers and display the result
if num1 > num2:
    print(f"{num1} is greater than {num2}.")
elif num1 < num2:
    print(f"{num1} is less than {num2}.")
else:
    print(f"{num1} is equal to {num2}.")