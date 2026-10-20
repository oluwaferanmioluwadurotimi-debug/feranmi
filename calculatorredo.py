def addition():
    numbers = input("Enter numbers separated by spaces: ").split()


    total = 0

    for number in numbers:
        total = total + int(number)

    return total

def subtraction():
    numbers = input("Enter numbers separated by spaces: ").split()
   
    total = int(numbers[0])


    for number in numbers[1:]:
        total = total - int(number)

    return total

def multiplication():
    numbers = input("Enter numbers separated by spaces: ").split()

    total = int(numbers[0])

    for number in numbers[1:]:
        total = total * int(number)

    return total

def division():
    numbers = input("Enter numbers separated by spaces: ").split()
   

    total = int(numbers[0])


    for number in numbers[1:]:
        number = int(number)

        if number == 0:
            print("You cannot divide by zero.")
            return
        
        total = total / int(number)
   
    return total

def calculator():
    print("\n--- CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        choice = input("choose an operation: ").strip()

        if choice == "1":
            result = addition()

        elif choice == "2":
            result = subtraction()

        elif choice == "3":
            result = multiplication()

        elif choice == "4":
            result = division()

        else:
            print("Invalid choice, Please choose an option.")
            return

        print("Result:", result)

calculator()





