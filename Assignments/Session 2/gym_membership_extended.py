# <p>Extend 'gym_member.py' to calculate `total_fee` 
# (monthly fee times plan months), 
# add a one-time `registration_fee` of ₹500, 
# and store the result in `amount_payable`, then print all three. 
# Use a monthly fee of ₹1200 and a 6-month plan, 
# so the amount payable is ₹7700. Hint: Write numbers without commas in code, 
# for example 1200.</p>

name = "Dhyey Gajjar"
gym_name = "Plus Fitness"
age = "20"
monthly_fee = 2000
months = 6
city = "Ahmedabad"
status_isactive = True 
registration_fee = 1000
total_fee = monthly_fee * months
amount_payable = total_fee + registration_fee
print("The name of the member is : ", name)
print("The Gym name of the member is : ", gym_name)
print("The age of the member is : ", age)
print("The fees of the member is: ", monthly_fee)
print("The city of the member is: ", city)
print("The status_isactive : ",status_isactive)
print("Resitration_Amount: ",registration_fee)
print("total_fee: ",total_fee)

# Output
# The name of the member is :  Dhyey Gajjar
# The Gym name of the member is :  Plus Fitness
# The age of the member is :  20
# The fees of the member is:  2000
# The city of the member is:  Ahmedabad
# The status_isactive :  True
# Resitration_Amount:  1000
# total_fee:  12000