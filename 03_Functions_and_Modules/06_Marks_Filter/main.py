print("\n=== Marks Filter ===")

print("Original data:")
name = ["Chandana", "Ram", "Priya", "Ananya"]
marks = [60, 50, 40, 30]

#zip() to pair names with marks.
result = list(zip(name, marks))
print("Paired data:")
print(result)
#filter() to filter out the students who have passed (marks >= 40)
passed = list(filter(lambda mark: mark >= 40, marks))
print("Students who have passed:")
print(passed)
#map() to add bonus marks to each student
bonus_marks = list(map(lambda mark: mark + 5, marks))
print("Students with bonus marks:")
print(bonus_marks)