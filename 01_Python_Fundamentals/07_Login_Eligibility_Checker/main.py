# Login Eligibility Checker
print("\n=== Login Eligibility Checker ===")
username = "Student"
password = "student@2026"
username = input("Enter your username: ")
password = input("Enter your password: ")

# Check if the entered username and password match the predefined credentials
if username == "Student" and password == "student@2026":
    print("Login successful! Welcome, Student.")
else:
    print("Login failed! Invalid username or password.")