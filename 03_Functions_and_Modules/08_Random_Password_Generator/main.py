print("\n===Random Password Generator===")

import random
import string

n = int(input("Enter the length of the password: "))
character = string.ascii_letters + string.digits + string.punctuation
password = random.choices(character, k=n)
print("Randomly generated password is: ", ''.join(password))