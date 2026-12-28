print("\n===Simple Sorting Tool===")

name_list = ["Chandana", "Ram", "Priya", "Ananya"]
num_list = [6,5,4,3,2,1]

result = sorted(num_list)
print(result)

# sorts the list based on the length of the name
print(name_list)
res = sorted(name_list, key=lambda name: len(name))
print(res)

# sorts the list in reverse order
print(sorted(num_list, reverse=True))