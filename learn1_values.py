print("Print Python")

# formatting string using f-string
print(f"Print Python {"Shraddha"}")

print(2+3)

# Python evaluates expressions before printing them.
print(10/4)

# The main built-in value types here are `int` (whole numbers), `float` (decimal numbers), `str` (text), and `bool` (`True` or `False`). `None` represents the absence of a value.
print(type(9))  # <class 'int'>
print(type(2.10))  # <class 'float'>
print(type("Shraddha"))  # <class 'str'>
print(type(True))  # <class 'bool'>

print(17 // 5)
# Floor division (//). This operator divides the first number by the second and rounds the result down to the nearest whole integer. 
# Standard division (17 / 5) equals 3.4. Dropping the decimal and rounding down gives 3

print(17 % 5)
# Modulus operator (%). This operator returns the remainder of the division of the first number by the second. 
# In this case, 17 divided by 5 equals 3 with a remainder of 2, so the result of 17 % 5 is 2.

print(2 ** 3)
# Exponentiation operator (**). This operator raises the first number to the power of the second number. 
# In this case, 2 raised to the power of 3 equals 8.

print((12 + 8) / 4)
# 1. Parentheses first: 12 + 8 evaluates to 20.
# 2. Division: 20 / 4 evaluates to 5.0.

# print("5" + 2)
# This line will raise a TypeError because you cannot concatenate a string ("5") and an integer (2) directly.