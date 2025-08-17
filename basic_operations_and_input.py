# a = 10
# b = 3

# print(f"Addition: {a+b}")
# print(f"Subtraction: {a-b}")
# print(f"Multiplication: {a*b}")
# print(f"Division: {a/b}")
# print(f"Integer Division: {a//b}") #rounds down
# print(f"Remainder: {a%b}")
# print(f"Power: {a**b}")

# #Getting input from user

# name = input("What is your name?")
# age = input("What is your age?")

# print(f"Hello, {name}. You are {age} years old.")

# num1 = int(input("Enter first number:"))
# num2 = int(input("Enter second number:"))

# sum_result = num1+num2
# product = num1*num2

# print(f"Sum: {sum_result}")
# print(f"Product: {product}")

#Simple Calculator
print("Simple Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Choose operation (1-4): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1": 
    result = num1+num2 #where result/math is happening
    print(f"{num1} + {num2} = {result}")
elif choice == "2": #elif must follow if
    result = num1-num2
    print(f"{num1} - {num2} = {result}")
elif choice == "3":
    result = num1*num2
    print(f"{num1} * {num2} = {result}")
elif choice == "4":
    if num2 != 0:
        result = num1/num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: cannot divide by zero")
else:
    print("Invalid choice")