print("===== SIMPLE CALCULATOR =====")

while True:
    # Input numbers
    num1 = float(input("\nEnter first number: "))
    num2 = float(input("Enter second number: "))

    # Menu
    print("\nChoose operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == "1":
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    elif choice == "2":
        print(f"Result: {num1} - {num2} = {num1 - num2}")
    elif choice == "3":
        print(f"Result: {num1} * {num2} = {num1 * num2}")
    elif choice == "4":
        if num2 != 0:
            print(f"Result: {num1} / {num2} = {num1 / num2}")
        else:
            print("Error: Division by zero is not allowed.")
    elif choice == "5":
        print("Exiting calculator... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")