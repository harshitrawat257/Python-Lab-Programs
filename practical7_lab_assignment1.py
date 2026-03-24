def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Error"
    return a / b

def mod(a, b):
    if b == 0:
        return "Error"
    return a % b

while True:
    print("1 Addition")
    print("2 Subtraction")
    print("3 Multiplication")
    print("4 Division")
    print("5 Modulus")
    print("6 Exit")

    choice = int(input())

    if choice == 6:
        break

    a = float(input())
    b = float(input())

    if choice == 1:
        print(add(a, b))
    elif choice == 2:
        print(sub(a, b))
    elif choice == 3:
        print(mul(a, b))
    elif choice == 4:
        print(div(a, b))
    elif choice == 5:
        print(mod(a, b))