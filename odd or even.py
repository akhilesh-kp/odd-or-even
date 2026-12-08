import random

print("================================")
print("       HAND CRICKET GAME")
print("       HUMAN vs COMPUTER")
print("================================")

# TOSS
print("\n----- TOSS -----")

choice = input("Choose Odd or Even: ").lower()
human = int(input("Enter a number (1-6): "))

computer = random.randint(1, 6)

print("You:", human)
print("Computer:", computer)

total = human + computer

if total % 2 == 0:
    result = "even"
else:
    result = "odd"

print("Total:", total)
print("Result:", result)

# Decide toss winner
if choice == result:
    print("\nYou won the toss!")
    toss_winner = "human"
else:
    print("\nComputer won the toss!")
    toss_winner = "computer"

# Choose batting or bowling
if toss_winner == "human":
    toss_choice = input("Choose Batting or Bowling: ").lower()

    while toss_choice not in ["batting", "bowling"]:
        toss_choice = input("Enter Batting or Bowling: ").lower()

    if toss_choice == "batting":
        first_batsman = "human"
    else:
        first_batsman = "computer"

else:
    toss_choice = random.choice(["batting", "bowling"])
    print("Computer chooses:", toss_choice)

    if toss_choice == "batting":
        first_batsman = "computer"
    else:
        first_batsman = "human"

# FIRST INNINGS
print("\n----- FIRST INNINGS -----")

if first_batsman == "human":
    print("You are batting!")
else:
    print("Computer is batting!")

score1 = 0

while True:

    if first_batsman == "human":
        bat = int(input("\nEnter your run (1-6): "))
        bowl = random.randint(1, 6)

        print("Computer bowls:", bowl)

    else:
        bat = random.randint(1, 6)
        print("\nComputer bats:", bat)

        bowl = int(input("Enter your bowling number (1-6): "))

    if bat == bowl:
        print("OUT! One wicket lost.")
        break

    score1 = score1 + bat
    print("Current score:", score1)

print("\nFirst innings score:", score1)

# SECOND INNINGS
print("\n----- SECOND INNINGS -----")

if first_batsman == "human":
    second_batsman = "computer"
    print("Computer is batting!")
else:
    second_batsman = "human"
    print("You are batting!")

score2 = 0
target = score1 + 1

print("Target:", target)

while score2 < target:

    if second_batsman == "human":
        bat = int(input("\nEnter your run (1-6): "))
        bowl = random.randint(1, 6)

        print("Computer bowls:", bowl)

    else:
        bat = random.randint(1, 6)
        print("\nComputer bats:", bat)

        bowl = int(input("Enter your bowling number (1-6): "))

    if bat == bowl:
        print("OUT! One wicket lost.")
        break

    score2 = score2 + bat
    print("Current score:", score2)

# FINAL RESULT
print("\n========== MATCH RESULT ==========")

if first_batsman == "human":
    print("Your score:", score1)
    print("Computer score:", score2)
else:
    print("Computer score:", score1)
    print("Your score:", score2)

if score1 > score2:
    if first_batsman == "human":
        print("YOU WIN!")
    else:
        print("COMPUTER WINS!")

elif score2 > score1:
    if first_batsman == "human":
        print("COMPUTER WINS!")
    else:
        print("YOU WIN!")

else:
    print("MATCH DRAW!")

print("========== GAME OVER ==========")
