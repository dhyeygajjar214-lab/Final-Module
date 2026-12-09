# 1.
# <p>Write 'password_checker.py' that asks for a password and prints its length with `len()`, its first character, its last character using index -1, and the password written backwards using slicing. Test with 'Tops@2026'. Hint: The slice `text[::-1]` reverses a string.</p>
# 2.
# <p>Extend 'password_checker.py' with a for loop over the password that counts digits, uppercase letters, lowercase letters and special characters (anything else), using `isdigit()`, `isupper()` and `islower()`. For 'Tops@2026' the counts must be 4, 1, 3 and 1. Print all four counts.</p>
# 3.
# <p>Add a strength rating to 'password_checker.py' using if-elif-else: 'Strong' if the length is 8 or more and every one of the four counts is at least 1, 'Medium' if the length is 6 or more with at least one digit and one letter, otherwise 'Weak'. Test with 'Tops@2026', 'tops2026' and 'abcde'.</p>
# 4.
# <p>Finish 'password_checker.py' by printing a masked version that keeps the first 2 and last 2 characters and replaces the middle with stars, so 'Tops@2026' shows as 'To*****26'. Run the program for 'Tops@2026', 'tops2026' and 'abcde', and paste the outputs as a comment at the end of the file. Hint: Repeat a star with `"*" * 5`; use slices for the first and last 2 characters.</p>


password = input("Enter password: ")

print("Password length:", len(password))
print("First character:", password[0])
print("Last character:", password[-1])
print("Reversed password:", password[::-1])

digits = 0
uppercase = 0
lowercase = 0
special = 0

for char in password:
    if char.isdigit():
        digits = digits + 1
    elif char.isupper():
        uppercase = uppercase + 1
    elif char.islower():
        lowercase = lowercase + 1
    else:
        special = special + 1

print("Digits:", digits)
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Special characters:", special)

if len(password) >= 8 and digits >= 1 and uppercase >= 1 and lowercase >= 1 and special >= 1:
    strength = "Strong"
elif len(password) >= 6 and digits >= 1 and (uppercase + lowercase) >= 1:
    strength = "Medium"
else:
    strength = "Weak"

print("Password strength:", strength)

if len(password) >= 4:
    masked = password[:2] + "*" * (len(password) - 4) + password[-2:]
else:
    masked = "*" * len(password)

print("Masked password:", masked)

# Output -
# Password length: 13
# First character: D
# Last character: 1
# Reversed password: 16324380yeyHD
# Digits: 8
# Uppercase: 2
# Lowercase: 3
# Special characters: 0
# Password strength: Medium
# Masked password: DH*********61