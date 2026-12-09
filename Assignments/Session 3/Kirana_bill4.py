
# <p>Finish 'kirana_bill.py' by printing the final total a
# gain as whole rupees, converted with `int()`. 
# Then run it for 4 units at ₹45.50 and for 2 units at ₹150, 
# and paste both bills as a comment at the end of the file. 
# Hint: `int(191.1)` gives 191; 
# it cuts the decimal part and does not round.</p>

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
whole_total = int(total)
print("Whole Rupees:\t₹" + str(whole_total))

# Output -
# Enter customer name: hefjhf
# Enter item name: wheat   
# Enter quantity: 20
# Enter price per unit: 500
#         "DHYEY KIRANA STORE"

# Customer:       hefjhf
# Item:           wheat
# Quantity:       20

# Amount:         ₹10000.0
# GST (5%):       ₹500.0
# Final Total:    ₹10500.0
# Whole Rupees:   ₹10500