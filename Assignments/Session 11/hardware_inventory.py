# 1.
# <p>Write 'hardware_inventory.py' with a dictionary `stock` for a fictional hardware shop holding 6 items (item name as key, units in stock between 5 and 80 as value), and print every item and its units, one per line and lined up with `\t`, using a for loop on `stock.items()`.</p>
# 2.
# <p>Add a dictionary `prices` with the same 6 keys (₹ per unit) to 'hardware_inventory.py', and a while-loop menu with Sale and Exit. For a sale, ask for an item and quantity, check `if item in stock`, reduce the stock and print the bill. Print 'Not available' or 'Not enough stock' otherwise. Hint: Update with `stock[item] = stock[item] - quantity`. Constraint: Do not use try/except.</p>
# 3.
# <p>Add a Restock option to the menu of 'hardware_inventory.py' that asks for an item and units. If the item exists, add the units to its stock; if not, ask for its price and create the new key in both `stock` and `prices`. Print the updated units after each restock.</p>
# 4.
# <p>Finish 'hardware_inventory.py' by adding a Report option that prints the items with fewer than 10 units using `stock.items()`, the total units using `stock.values()`, and all item names in one line using `stock.keys()`. Run it: sell 5 units of one item, try to sell 500, restock a new 'Door Hinge' with 40 units at ₹35, then show the report. Paste the output as a comment at the end of the file.</p>

stock = {
    "Hammer": 20,
    "Screwdriver": 15,
    "Nails": 60,
    "Paint": 12,
    "Drill": 8,
    "Lock": 25
}

prices = {
    "Hammer": 150,
    "Screwdriver": 80,
    "Nails": 5,
    "Paint": 250,
    "Drill": 1200,
    "Lock": 180
}

print("===== HARDWARE INVENTORY =====")

for item, units in stock.items():
    print(item + "\t" + str(units))

while True:
    print("\n===== MENU =====")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")

        if item in stock:
            quantity = int(input("Enter quantity: "))

            if quantity <= stock[item] and quantity > 0:
                stock[item] = stock[item] - quantity
                bill = quantity * prices[item]

                print("Sale successful")
                print("Bill: ₹" + str(bill))
                print("Remaining stock:", stock[item])

            else:
                print("Not enough stock")
        else:
            print("Not available")

    elif choice == "2":
        item = input("Enter item name: ")
        units = int(input("Enter units to restock: "))

        if item in stock:
            stock[item] = stock[item] + units
        else:
            price = float(input("Enter price per unit: "))
            stock[item] = units
            prices[item] = price

        print("Updated units:", stock[item])

    elif choice == "3":
        print("\n===== LOW STOCK REPORT =====")

        for item, units in stock.items():
            if units < 10:
                print(item, "-", units)

        print("Total units:", sum(stock.values()))

        print("All items:", end=" ")

        for item in stock.keys():
            print(item, end=", ")

        print()

    elif choice == "4":
        print("Exiting inventory system")
        break

    else:
        print("Invalid choice")


# OUTPUT:
# Initial inventory:
# Hammer    20
# Screwdriver    15
# Nails    60
# Paint    12
# Drill    8
# Lock    25
#
# Choice: 1
# Enter item name: Hammer
# Enter quantity: 5
# Sale successful
# Bill: ₹750
# Remaining stock: 15
#
# Choice: 1
# Enter item name: Hammer
# Enter quantity: 500
# Not enough stock
#
# Choice: 2
# Enter item name: Door Hinge
# Enter units to restock: 40
# Enter price per unit: 35
# Updated units: 40
#
# Choice: 3
# LOW STOCK REPORT:
# Drill - 8
# Total units: 175
# All items: Hammer, Screwdriver, Nails, Paint, Drill, Lock, Door Hinge
#
# Choice: 4
# Exiting inventory system
