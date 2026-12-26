print("\n===Student Records ===")

dict_student_records = {
    1 : {
        "name": "Chandu",
        "age": 20,
        "grade": "A"
    },
    2 : {
        "name": "Chinnu",
        "age": 20,
        "grade": "A+"
    },
    3 : {
        "name": "Sravya",
        "age": 20,
        "grade": "B"
    },
    4 : {
        "name": "Dimpu",
        "age": 20,
        "grade": "C"
    }
}

user_choice = int(input("Enter the student ID to view the record : "))
if user_choice in dict_student_records:
    print(f"Student ID: {user_choice}")
    print(f"Name: {dict_student_records[user_choice]['name']}")
    print(f"Age: {dict_student_records[user_choice]['age']}")
    print(f"Grade: {dict_student_records[user_choice]['grade']}")
else:
    print(f"Student ID {user_choice} not found in the records")