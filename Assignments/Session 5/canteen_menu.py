# 1.
# <p>Write 'canteen_menu.py' with a list of 8 dish names for a fictional college canteen and use a for loop with a counter variable to print the menu as '1. Veg Sandwich', '2. Masala Dosa' and so on. Hint: Set `count = 0` before the loop and add 1 inside it; join text with `str(count)`. Constraint: Do not use list indexing or `enumerate()`.</p>
# 2.
# <p>Add a second list of 8 prices in ₹ (each between 15 and 120) to 'canteen_menu.py' and use a for loop to add up all the prices and count how many dishes cost more than ₹60, then print both numbers. Hint: Create `total = 0` and `costly_count = 0` before the loop.</p>
# 3.
# <p>Add a for loop with `range()` to 'canteen_menu.py' that prints a weekly offer slip for 6 days, such as 'Day 1: ₹10 off', where the discount starts at ₹10 and rises by ₹5 each day, ending with 'Day 6: ₹35 off'. Hint: `range(1, 7)` gives the numbers 1 to 6.</p>
# 4.
# <p>Finish 'canteen_menu.py' with a for loop over a canteen board name you invent (at least 15 characters, with spaces) that counts the vowels and the spaces, and prints both counts. Run the whole program and paste its output as a comment at the end of the file. Hint: Test each letter with `if letter in "aeiouAEIOU":`.</p>

dishes = [
    "Veg Sandwich",
    "Masala Dosa",
    "Pav Bhaji",
    "Paneer Roll",
    "Veg Burger",
    "Cheese Pizza",
    "Samosa",
    "Chole Kulche"
]

count = 0

for dish in dishes:
    count = count + 1
    print(str(count) + ". " + dish)


prices = [40, 60, 80, 90, 50, 120, 20, 70]

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("\nTotal Price: ₹" + str(total))
print("Dishes above ₹60: " + str(costly_count))


for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": ₹" + str(discount) + " off")


board_name = "Ganpat College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:

    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("\nVowels: " + str(vowel_count))
print("Spaces: " + str(space_count))


# OUTPUT
# 1. Veg Sandwich
# 2. Masala Dosa
# 3. Pav Bhaji
# 4. Paneer Roll
# 5. Veg Burger
# 6. Cheese Pizza
# 7. Samosa
# 8. Chole Kulche

# Total Price: ₹530
# Dishes above ₹60: 4
# Day 1: ₹10 off
# Day 2: ₹15 off
# Day 3: ₹20 off
# Day 4: ₹25 off
# Day 5: ₹30 off
# Day 6: ₹35 off

# Vowels: 8
# Spaces: 2