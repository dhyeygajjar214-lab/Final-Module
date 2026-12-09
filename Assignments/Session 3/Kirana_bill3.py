# <p>Format the bill in 'kirana_bill.py' using escape characters: print your made-up shop name inside double quotes using `\"`, put a blank line between the customer details and the amounts using `\n`, and line up every label and amount using `\t`. Constraint: Use only print() with escape characters; do not use f-strings or `format()`.</p>

customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))
amount = quantity * price
gst = amount * 5 / 100
total = amount + gst

print("\t\"DHYEY KIRANA STORE\"")
print("\nCustomer:\t" + customer_name)
print("Item:\t\t" + item_name)
print("Quantity:\t" + str(quantity))

print("\nAmount:\t\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(total))

# output -
# Enter customer name: Dhyey
# Enter item name: kiwi
# Enter quantity: 100
# Enter price per unit: 10
#         "DHYEY KIRANA STORE"

# Customer:       Dhyey
# Item:           kiwi
# Quantity:       100

# Amount:         ₹1000.0
# GST (5%):       ₹50.0
# Final Total:    ₹1050.0