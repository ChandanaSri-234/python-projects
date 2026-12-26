print("\n===Even Number Extractor ===")

num = []

count = int(input("Enter the number of elements in the list : "))

for i in range(count):
    number = int(input(f"Enter element {i+1} : "))
    num.append(number)
print(f"List of numbers : {num}")

if len(num) == 0:
    print("No numbers found in the list")
    print("Please enter some numbers in the list to extract even numbers")

if len(num) > 0:
    even_num = []
    for i in num:
        if i % 2 == 0:
            even_num.append(i)
    print(f"List of even numbers : {even_num}")
    if len(even_num) == 0:
        print("No even numbers found in the list")