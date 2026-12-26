print("\n===Contact book ===")
contact_book = {
    "chandu" : "1234567890",
    "chinnu" : "2345678901",
    "sravya" : "3456789012",
    "dimpu" : "5678901234"
}

while True:
    print("\n Menu")
    print("1->Search contacts through names")
    print("2->Update any existing contact")
    print("3->Delete any existing contact")
    print("4->Add a new contact")
    print("5->View Contact book")
    print("6->Exit")

    user_choice = int(input("Enter your Choice : "))

    if user_choice == 1:
        search_name = input("Enter the name to search the contact : ")
        if search_name in contact_book:
            print(f"Contact number of {search_name} is {contact_book[search_name]}")
        else:
            print(f"Contact number of {search_name} not found in the contact book")
    elif user_choice == 2:
        name = input("Enter the contact name to be updated :")
        if name in contact_book:
            new_number = input(f"Enter the new contact number for {name} : ")
            contact_book[name] = new_number
            print(f"Contact number of {name} updated successfully")
    elif user_choice == 3:
        name = input("Enter the contact name to be deleted :")
        if name in contact_book:
            del contact_book[name]
            print(f"Contact {name} deleted successfully")
        else:
            print(f"Contact {name} not found in the contact book")
    elif user_choice == 4:
        name = input("Enter the contact name to be added :")
        if name not in contact_book:
            number = input(f"Enter the contact number for {name} : ")
            contact_book[name] = number
            print(f"Contact {name} added successfully")
        else:
            print(f"Contact {name} already exists in the contact book")
    elif user_choice == 5:
        print("Contact book:")
        for name, number in contact_book.items():
            print(f"{name}: {number}")
    elif user_choice == 6:
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")
