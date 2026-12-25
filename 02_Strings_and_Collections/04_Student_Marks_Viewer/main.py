print("\n=== Student Marks Viewer ===")

student_marks = (85, 92, 78, 96, 88)

while True:
    print("\nMenu:")
    print("1-> View all Marks")
    print("2-> View Highest Marks")
    print("3-> View Lowest Marks")
    print("4-> View Average Marks")
    print("5-> Exit")

    user_choice = int(input("Enter your choice (1-5): "))
    
 
    if user_choice == 5:
        print("Exiting the Student Marks Viewer.")
        break

    while True:
        if user_choice == 1:
            print(f"All Marks: {student_marks}")
            break
        elif user_choice == 2:
            print(f"Highest Marks: {max(student_marks)}")
            break
        elif user_choice == 3:
            print(f"Lowest Marks: {min(student_marks)}")
            break
        elif user_choice == 4:
            average_marks = sum(student_marks) / len(student_marks)
            print(f"Average Marks: {average_marks:.2f}")
            break
        elif user_choice == 5:
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
            break

