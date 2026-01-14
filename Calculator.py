print("Simple Calculator")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Choose operation:")
print("1. Multiplication")
print("2. Division")
print("3. Addition")
print("4. Subtraction")

choice = input("Enter choice (1/2/3/4): ")

if choice == "1":
    print("Result =", a * b)

elif choice == "2":
    if b != 0:
        print("Result =", a / b)
    else:
        print("Error: Division by zero")

elif choice == "3":
    print("Result =", a + b)

elif choice == "4":
    print("Result =", a - b)

else:
    print("Invalid choice")
