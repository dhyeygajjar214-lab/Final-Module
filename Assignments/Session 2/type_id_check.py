# <p>Write 'type_id_check.py' 
# that stores a fee (int), a rate (float), 
# a gym name (str), an open flag (bool), 
# a list of 3 workouts and a dictionary with a trainer's name and age, then prints the `type()` of each with a label. Then set `fee_copy = fee`, print `id(fee)` and `id(fee_copy)`, change `fee_copy` 
# to a new value and print both ids again.</p>

fee = 1200
rate = 5.5
gym_name = "Fitness Club"
is_open = True

workouts = ["Running", "Cycling", "Pushups"]

trainer = {
    "name": "Rahul",
    "age": 28
}

print("Fee:", type(fee))
print("Rate:", type(rate))
print("Gym Name:", type(gym_name))
print("Open:", type(is_open))
print("Workouts:", type(workouts))
print("Trainer:", type(trainer))

fee_copy = fee

print("\nBefore changing:")
print("Fee:", fee)
print("Fee Copy:", fee_copy)

fee_copy = 2000

print("\nAfter changing:")
print("Fee:", fee)
print("Fee Copy:", fee_copy)

# Output - 
# Fee: <class 'int'>
# Rate: <class 'float'>
# Gym Name: <class 'str'>
# Open: <class 'bool'>
# Workouts: <class 'list'>
# Trainer: <class 'dict'>

# Before changing:
# Fee: 1200
# Fee Copy: 1200

# After changing:
# Fee: 1200
# Fee Copy: 2000