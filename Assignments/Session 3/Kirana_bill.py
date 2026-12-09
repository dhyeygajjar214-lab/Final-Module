# <p>Write 'kirana_bill.py' that asks 
# for a customer name, an item name, 
# the quantity bought and the price per unit, 
# and prints one line with the customer, 
# item and quantity. Store the quantity using `int()` 
# and the price using `float()`. Hint: `input()` always returns text, 
# so convert before doing any arithmetic. Constraint: 
# Do not use if/else; it is not taught yet.</p>

customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")

quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

print("Customer: " + customer_name)
print("Item: " + item_name)
print("Quantity: " + str(quantity))

# output - 
# Enter customer name: Dhyey
# Enter item name: Apple 
# Enter quantity: 30
# Enter price per unit: 20
# Customer: Dhyey
# Item: Apple 
# Quantity: 30