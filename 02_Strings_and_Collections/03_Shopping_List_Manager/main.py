print("\n=== Shopping List Manager ===")

shopping_list = []

while True:
    print("\nMenu")
    print("1. Add an item to the shopping List")
    print("2. Remove an item from the shopping List")
    print("3. View the shopping List")
    print("4. Exit")

    user = int(input("Enter your choice (1-4): "))

    if user == 1:
        item = input("Enter the item to add: ")
        shopping_list.append(item)
        print(f"{item} has been added to the shopping list.")
    elif user == 2:
        item = input("Enter the item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} has been removed from the shopping list.")
        else:
            print(f"{item} is not in the shopping list.")
    elif user == 3:
        print("Shopping List:")
        for item in shopping_list:
            print(f"- {item}")
    elif user == 4:
        print("Exiting the Shopping List Manager.")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
