print("=== Unit Converter ===")
print("1. LB to KG")
print("2. MI to KM")
print("3. CUP to TBSP")

choice = input("Choose option to convert (1-3) ")
num1 = float(input("Enter number to convert: "))

if choice == "1":
    result = num1 * 0.453592
    print(f"{num1} lbs = {result} kgs")
elif choice == "2":
    result = num1 * 1.609344
    print(f"{num1} mi = {result} km")
elif choice == "3":
    result = num1 * 16
    print(f"{num1} cups = {result} tbsp")
else:
    print("Invalid Choice")