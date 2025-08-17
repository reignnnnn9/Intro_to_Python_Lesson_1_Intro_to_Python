print("Hello World")
print("Welcome to Python!")
print("Your first programming language")

name = "Python"

print("Hello " + name + "!!")
print(f"Welcome to {name} programming.")
print(name)

# Variables - cannot have space must use _
# Variables must be lower case

# Numbers
age = 25 # integer/int - whole number
height = 5.9 # float - decimal

# Strings
name = "Alice"
city = "Chicago"

# Boolean
is_student = True
is_old = False #True or False must be capital T or F

print(f"Name: {name}")
print(f"Age {age}")
print(f"Height {height}")
print(f"Is Student {is_student}")
#print(f"height " + height") Does not work

age_string = "25"
age_number = int(age_string) #converts string to int

num1 = 30
num1_as_string = str(num1) #converts int to string

temperature = 72.5
temp_as_string = str(temperature) #converts float to string

temp2_as_string = "95.3"
temp2_as_float = float(temp2_as_string) #converts string to float