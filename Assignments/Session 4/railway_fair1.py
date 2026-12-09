# <p>Write 'railway_fare.py' that asks for the journey distance in km and the travel class (SL, 3A or 2A) and prints the fare using one if-elif-else chain: SL at ₹0.80 per km, 3A at ₹2.10 per km and 2A at ₹3.00 per km. Print an error message for any other class. Hint: Convert the distance with `float()` before multiplying. Constraint: 
# Do not use loops.</p>

distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")
if travel_class == "SL":
    fare = distance * 0.80
    print("Railway Fare: ₹" + str(fare))

elif travel_class == "3A":
    fare = distance * 2.10
    print("Railway Fare: ₹" + str(fare))

elif travel_class == "2A":
    fare = distance * 3.00
    print("Railway Fare: ₹" + str(fare))

else:
    print("Error: Invalid travel class!")
# Output -
# Enter journey distance in km: 100
# Enter travel class (SL, 3A, 2A): 2A
# Railway Fare: ₹300.0