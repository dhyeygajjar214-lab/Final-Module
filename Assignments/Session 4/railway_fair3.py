# <p>Make 'railway_fare.py' reject bad input by printing a clear error message instead of a fare when the distance is zero or negative, the distance is above 3000 km, or the age is below 1 or above 120. Constraint: Use only if/elif/else; do not use try/except.</p>

distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")
age = int(input("Enter passenger age: "))

if distance <= 0:
    print("Error: Distance must be greater than 0!")

elif distance > 3000:
    print("Error: Distance cannot exceed 3000 km!")

elif age < 1:
    print("Error: Age must be at least 1!")

elif age > 120:
    print("Error: Age cannot exceed 120!")

else:

    if travel_class == "SL":

        base_fare = distance * 0.80

        if age >= 60:
            concession = base_fare * 40 / 100

        elif age < 12:
            concession = base_fare * 50 / 100

        else:
            concession = 0

        final_fare = base_fare - concession

    elif travel_class == "3A":

        base_fare = distance * 2.10
        concession = 0
        final_fare = base_fare

    elif travel_class == "2A":

        base_fare = distance * 3.00
        concession = 0
        final_fare = base_fare

    else:
        print("Error: Invalid travel class!")
        base_fare = 0
        concession = 0
        final_fare = 0

    if travel_class == "SL" or travel_class == "3A" or travel_class == "2A":

        print("\nBase Fare: ₹" + str(base_fare))
        print("Concession: ₹" + str(concession))
        print("Final Fare: ₹" + str(final_fare))

# Output -
# Enter journey distance in km: 200
# Enter travel class (SL, 3A, 2A): 3A
# Enter passenger age: 50

# Base Fare: ₹420.0
# Concession: ₹0
# Final Fare: ₹420.0