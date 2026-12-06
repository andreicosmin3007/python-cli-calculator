print("1. Addition \n2. Subtraction \n3. Multiplication \n4. Division")


# Addition
def addition():
    number_a = int(input("Enter the first number: "))
    number_b = int(input("Enter the second number: "))
    print(number_a + number_b)


# Substration
def substraction():
    number_a = int(input("Enter the first number: "))
    number_b = int(input("Enter the second number: "))
    print(number_a - number_b)


# Multiplication
def multiplication():
    number_a = int(input("Enter the first number: "))
    number_b = int(input("Enter the second number: "))
    print(number_a * number_b)


# Division
def division():
    number_a = int(input("Enter the first number: "))
    number_b = int(input("Enter the second number: "))
    print(number_a / number_b)


choice = int(input("Choose a calculation method: "))
while choice > 4:
    choice = int(input("Choose a calculation method: "))
else:
    match choice:
        case 1:
            addition()
        case 2:
            substraction()
        case 3:
            multiplication()
        case 4:
            division()
        case _:
            print("That is not a choice")
