print("==== Personal Profile Creator====")

#get user info
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
color = input("Enter your favorite color: ")
height = float(input("Enter your height in feet: "))

#calculate birth year
current_year = 2025
birth_year = current_year - age

#display profile
print("\n=== Your Profile ===")
print(f"Name: {name}")
print(f"Age: {age} years old")
print(f"Birth Year: {birth_year}")
print(f"City: {city}")
print(f"Favorite Color: {color}")
print(f"Height: {height} in feet")

#add some fun facts
print("\nFun Facts")
print(f"- You'll be {age+10} in 10 years")
print(f"- Your name has {len(name)} letters")
print(f"- You're {height*12:.0f} inches tall")