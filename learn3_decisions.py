# Notes: 
# Comparisons produce booleans: `==`, `!=`, `<`, `<=`, `>`, `>=`. 
# Use `if`, `elif`, and `else` to choose a branch. 
# The colon and consistent indentation matter; four spaces is conventional.

print("\n Checking grades: \n")
# score = int(input("Enter Score 0-100 : "))

# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# else:
#     grade = "Needs more study"
    
# print(grade)

# Combine conditions with `and`, `or`, and `not`. 
# `and` requires both conditions; `or` requires at least one. 
# Short-circuit evaluation skips a second expression when the first already decides the result.
print("\nValidating age & ticket: \n")
age = 20
has_ticket =  True
if age >= 18 and has_ticket:
    print("admit")

# _________________________________________________________________________________________________________________
# Exercise - 1: Decide whether an integer is positive, negative, or zero

print("\nChecking whether an integer is positive, negative, or zero : \n")
num = int (input ("Enter any Integer: "))

if num > 0:
    print ("Positive")
elif num < 0:
    print ("Negative")
else:
    print ("Zero")
    
# _________________________________________________________________________________________________________________
# Exercise - 2: Check whether a year is a leap year: divisible by 4 and not by 100, 
# unless divisible by 400. 
# test boundary years (like 1900, 2000, 2024, 2026)

print("\nChecking whether a year is a leap year: \n")
year = int (input(" Enter a year: "))
if (year % 4==0 and year %100 !=0) or (year %400==0):
    print (f"This : {year} : is Leap year !!")
else:
    print(f"This : {year} : is not leap year")

# _________________________________________________________________________________________________________________
# Exercise - 3: Classify a temperature as below 0, 0–29, or at least 30. 
# Test boundary values.
print("\nClassify a temperature as below 0, 0–29, or at least 30: \n")

def classify_temperature(temp):
    if temp < 0:
        return "Below 0"    
    elif temp <= 29:            # Covers 0 through 29 (assuming integers)
        return "0-29"
    else:                       # Covers 30 and above
        return "At least 30"
    
    
# Test boundary values
boundary_temps = [-1, 0, 29, 30, -0.1, 0.0, 29.9, 30.0]
for temp in boundary_temps:
    print(f"{temp}° -> {classify_temperature(temp)}")
