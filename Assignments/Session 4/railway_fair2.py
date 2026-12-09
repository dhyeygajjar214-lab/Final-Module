# <p>Extend 'railway_fare.py' to ask for the passenger's age and add a nested if inside the SL branch: age 60 or above gets 40 percent off, age below 12 gets 50 percent off, everyone else pays the full fare. 3A and 2A have no concession. Print the base fare, the concession amount and the final fare.</p>

distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")
age = int(input("Enter passenger age: "))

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
    exit()

print("Base Fare: ₹" + str(base_fare))
print("Concession: ₹" + str(concession))
print("Final Fare: ₹" + str(final_fare))

# Output -
# Enter journey distance in km: 200
# Enter travel class (SL, 3A, 2A): SL
# Enter passenger age: 25
# Base Fare: ₹160.0
# Concession: ₹0
# Final Fare: ₹160.0