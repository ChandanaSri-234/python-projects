# Grade Calculator
print("\n=== Grade Calculator ===")

# Get the marks from the user
marks = int(input("Enter your marks (0-100): "))

# Determine the grade based on the marks
if marks < 0 or marks > 100:
    print("Invalid marks entered. Please enter a value between 0 and 100.")
else:
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"
    print(f"Your grade is: {grade}")

    if grade == "A":
        print("Excellent work! Keep it up!")
    elif grade == "B":
        print("Good job! You can do even better!")
    elif grade == "C":
        print("You passed, but there's room for improvement.")
    elif grade == "D":
        print("You barely passed. Consider studying more.")
    else:
        print("You failed. Don't give up, try again!")