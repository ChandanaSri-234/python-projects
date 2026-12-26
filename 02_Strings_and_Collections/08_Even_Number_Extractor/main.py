print("\n===Even Number Extractor ===")

num = []

count_input = input("Enter the number of elements in the list : ")

if count_input.strip():
    count = int(count_input)

    for i in range(count):
        number = int(input(f"Enter element {i+1} : "))
        num.append(number)

if not num:
    print("No numbers found in the list. Please enter some numbers.")
else:
    print(f"List of numbers : {num}")
    even_num = []
    for i in num:
        if i % 2 == 0:
            even_num.append(i)
    print(f"List of even numbers : {even_num}")
    if len(even_num) == 0:
        print("No even numbers found in the list")