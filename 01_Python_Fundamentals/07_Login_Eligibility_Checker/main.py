print("\n=== Login Eligibility Checker ===")
username = "Student"
password = "student@2026"
username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "Student" and password == "student@2026":
    print("Login successful! Welcome, Student.")
else:
    print("Login failed! Invalid username or password.")