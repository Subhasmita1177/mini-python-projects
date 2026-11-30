def add(a, b):
    value = a + b
    print(str(a) + " + " + str(b) + " = " + str(value) + "\n")
def sub(a, b):
    value = a - b
    print(str(a) + " - " + str(b) + " = " + str(value)  + "\n")
def mul(a, b):
    value = a * b
    print(str(a) + " * " + str(b) + " = " + str(value) + "\n")
def div(a, b):
    value = a / b
    print(str(a) + " / " + str(b) + " = " + str(value) + "\n")

while True: 
    print("A . Addition")
    print("B . Subtraction")
    print("C . Multiplication")
    print("D . Division")
    print("E . Exit")
    choice = input("Enter your choice (e.g., a or A) : ")

    if choice == "a" or choice == "A":
        print("Addition")
        a = int(input("Enter your first number: "))
        b = int(input("Enter yout second number: "))
        add(a, b)
    elif choice == "b" or choice == "B":
        print("Subtraction")
        a = int(input("Enter your first number: "))
        b = int(input("Enter your second number: "))
        sub(a, b)
    elif choice == "c" or choice == "C":
        print("Multiplication")
        a = int(input("Enter your first number: "))
        b = int(input("Enter your second number: "))
        mul(a, b)
    elif choice == "d" or choice == "D":
        print("Division")
        a = int(input("Enter your first number: "))
        b = int(input("Enter your second number: "))
        if b == 0:
            print("Can not be divided by zero.")
        elif b > a:
            print("Enter a value less than first number.")
        else:
            div(a, b)
    elif choice == "e" or choice == "E":
        print("Program Ended")
        quit()                            
