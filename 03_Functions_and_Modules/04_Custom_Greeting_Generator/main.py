print("\n=== Custom Greeting Generator ===")

def func(greet="Hello", name="User"):
    return f"{greet},{name} !"

print(func())
print(func("Hi","chandu"))
print(func(greet = "Hi"))
print(func(name = "priya"))
print(func(greet = "Hello", name = "Latha"))
print(func(name = "Pallavi",greet = "Good Morning"))
print(func("Hey",name = "Ravi"))
print(func(name = "Ravi","Hey")) 