print("\n===Notes Viewer===")

# pathlib to handle file paths
from pathlib import Path

notes_file = Path(__file__).with_name("notes.txt")

try:
    with open(notes_file, "r") as file:
        notes = file.read()
        print(notes)
except FileNotFoundError:
    print("The file 'notes.txt' was not found. Please make sure the file exists.")

print("\n")