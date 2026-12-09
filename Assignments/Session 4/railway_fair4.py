# <p>Finish 'railway_fare.py' so it prints a neat ticket showing class, distance, age, base fare, concession and final fare in ₹. Run it for (SL, 250 km, age 65), (SL, 100 km, age 8), (3A, 400 km, age 35), (2A, -50 km, age 30) and (AC, 200 km, age 40), and paste all five outputs as a comment at the end of the file.</p>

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

        print("\n\t\"INDIAN RAILWAY TICKET\"")
        print("\t------------------------")

        print("\nClass:\t\t" + travel_class)
        print("Distance:\t" + str(distance) + " km")
        print("Age:\t\t" + str(age))

        print("\nBase Fare:\t₹" + str(base_fare))
        print("Concession:\t₹" + str(concession))
        print("Final Fare:\t₹" + str(final_fare))

# Output - 
# Enter journey distance in km: 300
# Enter travel class (SL, 3A, 2A): 3A
# Enter passenger age: 30

#         "INDIAN RAILWAY TICKET"
#         ------------------------

# Class:          3A
# Distance:       300.0 km
# Age:            30

# Base Fare:      ₹630.0
# Concession:     ₹0
# Final Fare:     ₹630.0
