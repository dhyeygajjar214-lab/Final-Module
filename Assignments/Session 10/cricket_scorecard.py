# 1.
# <p>Write 'cricket_scorecard.py' with a tuple `team_players` of 11 fictional player names. Use slicing to print the 2 openers, the middle order (positions 3 to 7) and the last 3 players using a negative index, and use indexing to print the captain (first name) and the last name in the tuple. Hint: In a slice the end index is not included.</p>
# 2.
# <p>Add a tuple `team_runs` of 11 integers between 0 and 120 to 'cricket_scorecard.py', in the same order as the players. Use a for loop to find the highest score, then use `team_runs.index(highest)` to print the top scorer's name from `team_players`. Constraint: Do not use `max()`.</p>
# 3.
# <p>Add a tuple `reserves` of 3 fictional names to 'cricket_scorecard.py' and join it to the players using the + sign to build the tuple `full_squad`. Print the squad size with `len()` and each name on its own line with a for loop.</p>
# 4.
# <p>Finish 'cricket_scorecard.py' by replacing player number 7 with the first reserve: convert `team_players` to a list, change that item, and convert it back to a tuple. Then print a final scorecard of 11 lines as 'name - runs' and the total runs. Paste the output as a comment at the end of the file. Constraint: Do not assign to a tuple index directly.</p>


team_players = (
    "Virat Kohli",
    "Rohit Sharma",
    "Shubman Gill",
    "Shreyas Iyer",
    "KL Rahul",
    "Hardik Pandya",
    "Ravindra Jadeja",
    "Rishabh Pant",
    "Jasprit Bumrah",
    "Mohammed Siraj",
    "Kuldeep Yadav"
)
print("Openers:", team_players[:2])
print("Middle order:", team_players[2:7])
print("Last 3 players:", team_players[-3:])
print("Captain:", team_players[0])
print("Last player:", team_players[-1])
team_runs = (45, 78, 12, 95, 34, 67, 110, 8, 56, 23, 19)
highest = team_runs[0]
for runs in team_runs:
    if runs > highest:
        highest = runs
top_index = team_runs.index(highest)
print("\nHighest score:", highest)
print("Top scorer:", team_players[top_index])
reserves = (
    "Suryakumar Yadav",
    "Axar Patel",
    "Arshdeep Singh"
)
full_squad = team_players + reserves
print("\nFull squad size:", len(full_squad))
for player in full_squad:
    print(player)
team_list = list(team_players)
team_list[6] = reserves[0]
team_players = tuple(team_list)
print("\nFINAL SCORECARD")
total_runs = 0
for i in range(len(team_players)):
    print(team_players[i], "-", team_runs[i])
    total_runs = total_runs + team_runs[i]
print("Total runs:", total_runs)


# OUTPUT:
# Openers: ('Virat Kohli', 'Rohit Sharma')
# Middle order: ('Shubman Gill', 'Shreyas Iyer', 'KL Rahul', 'Hardik Pandya', 'Ravindra Jadeja')
# Last 3 players: ('Jasprit Bumrah', 'Mohammed Siraj', 'Kuldeep Yadav')
# Captain: Virat Kohli
# Last player: Kuldeep Yadav

# Highest score: 110
# Top scorer: Ravindra Jadeja

# Full squad size: 14
# Virat Kohli
# Rohit Sharma
# Shubman Gill
# Shreyas Iyer
# KL Rahul
# Hardik Pandya
# Ravindra Jadeja
# Rishabh Pant
# Jasprit Bumrah
# Mohammed Siraj
# Kuldeep Yadav
# Suryakumar Yadav
# Axar Patel
# Arshdeep Singh

# FINAL SCORECARD
# Virat Kohli - 45
# Rohit Sharma - 78
# Shubman Gill - 12
# Shreyas Iyer - 95
# KL Rahul - 34
# Hardik Pandya - 67
# Suryakumar Yadav - 110
# Rishabh Pant - 8
# Jasprit Bumrah - 56
# Mohammed Siraj - 23
# Kuldeep Yadav - 19
# Total runs: 547