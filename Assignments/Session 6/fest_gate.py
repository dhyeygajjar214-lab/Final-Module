# 1.
# <p>Write 'fest_gate.py' that uses a while loop to keep asking for visitor names at the gate of a fictional college fest until the user types 'done', then prints how many visitors entered, not counting 'done'. Hint: Ask for the first name before the loop and ask again at the end of each round. Constraint: Do not use break; it is taught later.</p>
# 2.
# <p>Add a volunteer code check at the start of 'fest_gate.py': give 3 attempts to enter the secret code 'FEST26' using a while loop with an `attempts` counter, and print 'Gate unlocked' or 'Locked after 3 wrong attempts'. Hint: Keep a flag `unlocked = False` and stop the loop when it becomes True or attempts reach 3. Constraint: Do not use break.</p>

attempts = 0
unlocked = False

while attempts < 3 and unlocked == False:
    code = input("Enter volunteer code: ")
    attempts = attempts + 1

    if code == "FEST26":
        unlocked = True

if unlocked:
    print("Gate unlocked")

    count = 0
    name = input("Enter visitor name (or done to stop): ")

    while name.lower() != "done":
        count = count + 1
        name = input("Enter visitor name (or done to stop): ")

    print("Total visitors entered:", count)

else:
    print("Locked after 3 wrong attempts")

# Output -
# Enter volunteer code: FEST25
# Enter volunteer code: FEST26
# Gate unlocked
# Enter visitor name (or done to stop): Dhyey
# Enter visitor name (or done to stop): done
# Total visitors entered: 1

# ~/Documents/Assignments 
# ❯ /bin/python3 "/fest_gate.py"
# Enter volunteer code: efwef
# Enter volunteer code: efwef
# Enter volunteer code: fwe
# Locked after 3 wrong attempts
