
# <p>Extend 'kirana_bill.py' to calculate the item amount
# (quantity times price), GST at a fixed 5 percent, 
# and the final total, and print each on its own line, 
# for example 'GST (5%): ₹9.1', joining text and numbers with `str()` 
# and the + sign. Test with 4 units at ₹45.50. 
# Hint: Calculate GST as `amount * 5 / 100`.</p>


customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))
amount = quantity * price
gst = amount * 5 / 100
total = amount + gst
print("Customer: " + customer_name)
print("Item: " + item_name)
print("Quantity: " + str(quantity))

print("Item Amount: ₹" + str(amount))
print("GST (5%): ₹" + str(gst))
print("Final Total: ₹" + str(total))

# Output - 
# Enter customer name: Dhyey
# Enter item name: mangoes
# Enter quantity: 40
# Enter price per unit: 50
# Customer: Dhyey
# Item: mangoes
# Quantity: 40
# Item Amount: ₹2000.0
# GST (5%): ₹100.0
# Final Total: ₹2100.0