
def addition(a, b):
    print(a + b)

def subtraction(a, b):
    print(a - b)

def multiplication(a, b):
    print(a * b)

def division(a, b):
    if b == 0:
        print("Division by zero is not possible")
    else:
        print(a / b)


add = "+"
sub = "-"
mul = "*"
div = "/"

print(add)
print(sub)
print(mul)
print(div)

choose = input("Enter one of the operations: ")

a = int(input("Enter the 1st number: "))
b = int(input("Enter the 2nd number: "))

if choose == add:
    addition(a, b)
elif choose == sub:
    subtraction(a, b)
elif choose == mul:
    multiplication(a, b)
elif choose == div:
    division(a, b)
else:
    print("Invalid operation!")
