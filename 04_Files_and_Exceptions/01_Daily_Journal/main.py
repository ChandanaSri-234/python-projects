print("\n===Daily Journal===")

import datetime

today = datetime.date.today()
print(today.strftime("%d %m %y"))

entry = input(f"Enter your journal entry for {today.strftime('%d %m %y')}: ")

with open("journal.txt", "a") as file:
    file.write(f"{today.strftime('%d %m %y')}: {entry}\n")

print("Your journal entry has been saved.")

file = open("journal.txt", "r")
print(file.read())
file.close()

