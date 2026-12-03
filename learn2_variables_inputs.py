# A variable names a value. Use descriptive `snake_case` names. 
# `input` always returns a string, even if the person types digits. 
# Convert before doing arithmetic. 
# A Python variable is not tied to a type

name = input("What is your name? ")
print(f"Hello : {name}")

age_text = input("How old are you? ")
age = int(age_text)  # Convert the input string to an integer
print(f"Next year you will be {age + 1}")

print(int("12")) 
# converts whole-number text

print(float("12.5"))
# converts decimal text

print(str(12))
# makes text

price = 15.3
quantity = 2
total = price * quantity
print(f"Total: {total}")

# variables, their types, and type hints
customer_name = "Meera"
cups = 2
price_per_cup = 45.5
is_member = True

print(customer_name)
print(cups)
print(price_per_cup)
print(is_member)

print(type(customer_name))
print(type(cups))
print(type(price_per_cup))
print(type(is_member))

print(f"{customer_name} ordered {cups} cups at Rs {price_per_cup} each")

# --------------------------------------------------------------------------------------------------------------
# Exercise 1] : Convert Celsius to Fahrenheit

# Convert a Single Value
print("\nConvert Celsius to Fahrenheit : a Single Value\n")
celsius = 25
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C is equal to {fahrenheit}°F") 

celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"{celsius}°C is {fahrenheit:.2f}°F")

# Reusable Function
print("\nConvert Celsius to Fahrenheit : Reusable function\n")
def celsius_to_fehrenheit(celsius):
    return(celsius *9/5) +32

# Example: Todays morning temperature
print(celsius_to_fehrenheit(24))


# --------------------------------------------------------------------------------------------
# Exercise 2] : What happens if someone enters `hello` when `float` is expected? 
print("\nWhat happens if someone enters `hello` when `float` is expected? \n")
celsius = float(input("Enter temperature in Celsius : "))
# if User types: hello >>>>> Output: ValueError: could not convert string to float: 'hello'


    