print("\n=== Duplicate Remover ===")

user_input = input("Enter a list of items separated by commas: ")
items = user_input.lower().split(",")
my_set = set(items)

print(f"The original list is {items}")
print(f"The list with duplicates removed is {my_set}")
print(f"The number of unique items in the list is {len(my_set)}")

print("\n")