# A string is text
# Every piece of text in a program is a string: a row of characters, written between quotes.
# Double quotes and single quotes make the same kind of string. 
# Choose the one that is not inside the text: a sentence holding double quotes goes between single quotes.
# len() counts the characters, spaces included
# Strings cannot be changed in place. String methods return a new value.

word = "Python"
print(word[0])       # P
print(word[1])       # y
print(word[2])       # t
print(word[-1])      # n
print(word[1:4])     # yth
print(word[::-1])    # nohtyP
print(len(word))     # 6 

text="  Horror Stories  "
# + joins two strings into one, 
print(f"{text}" +" Book")

# * repeats a string, 
print((text+" ")*5)

# Method	What it gives back	
# .strip()	The text without spaces at either end	
# .lower()	The text in small letters	
# .upper()	The text in capital letters
# .title()	Each word with a capital first letter
# .replace(old, new)	The text with every old replaced by new	
print(text.strip())
print(text.lower())
print(text.upper())
print(text.title())
print(text.replace("Stories","Movies"))

# .startswith(text) and .endswith(text) give True or False.
# .find(text) gives the index where text first appears, or -1 if it does not.
# .count(text) gives how many times text appears.
# split() returns a list
# join() combines an iterable of strings

print((text.startswith("  Horror"))==True)
print((text.endswith("Stories  "))==True)
print(text.count("r"))
print("red,blue".split(","))
print("-".join(["2026", "09", "25"]))

# Escape	Stands for
# \n	a new line
# \t	a tab
# \\	one backslash
# \"	a double quote, inside a string between double quotes

print("Line one\nLine two")
print("Item:\tSamosa")
print("C:\new\tests")
print(r"C:\new\tests")

# strings.py: text, its characters, and its methods
first_name = "Meera"
greeting = "Hello, " + first_name + "!"
print(greeting)
print("-" * 20)
print(len(greeting))

item = "masala chai"
print(item[0])
print(item[-1])
print(item[0:6])
print(item[7:])

typed = "  Masala Chai  "
print(f"[{typed.strip()}]")
print(typed.strip().lower())
print(typed.strip().upper())
print(typed.strip().replace("Chai", "Coffee"))
print(f"[{typed}]")

test_id = "TC-101: Login with a valid password"
print(test_id.startswith("TC-"))
print(test_id.endswith("password"))
print("Login" in test_id)
print("login" in test_id)
print(test_id.find(":"))

name = "Samosa"
price_text = "25"
print(f"{'Item':<12}{'Price':>6}")
print(f"{name:<12}{price_text:>6}")

# _________________________________________________________________________________________________________________
# Exercise - 1: 

print("\nCount vowels in a sentence without using external packages")
sentence = "Hey, Shraddha Learn Python"
vowels = "aeiouAEIOU"

count = sum(1 for char in sentence if char in vowels)
print(count)

print("\nUsing for loop: ")
count = 0
for char in sentence.lower():
    if char in vowels:
        count += 1
print(count)        

    
# _________________________________________________________________________________________________________________
# Exercise - 2: Check whether a word is a palindrome regardless of capitalization
# Convert the word to lowercase using .lower() and compare it to its reversed version using slicing ([::-1]):

print("\nCheck whether a word is a palindrome regardless of capitalization:")
# word="Carrace" Racecar
word="Racecar" 

clean_word = word.lower()

chk_is_palindrome = clean_word == clean_word[::-1]
# [::-1]: Reverses the string from end to start
# ==: Compares the normalized word with its reversed version and returns True or False

print(chk_is_palindrome)

print("\nReusable Function: ")
def is_palindrome(text) :
    # Keep only letters and numbers, converted to lowercase
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("Madam"))
print(is_palindrome("A man, a plan, a canal: Panama")) 
print(is_palindrome("Python"))

# _________________________________________________________________________________________________________________
# Exercise - 3: Ask for a name with accidental spaces and greet the trimmed, title-cased version. 
# Empty input needs special treatment if you index it
# .strip() to remove accidental outer spaces

print("\nAsk for a name with accidental spaces and greet the trimmed, title-cased version:")
basic_name = (input("Enter name: "))
clean_name = basic_name.strip().title()

print(clean_name)

if clean_name:
    print(f"Hello, {clean_name}!!, Your initial is {clean_name[0]}.")
else:
    print("You have not entered correct name")
