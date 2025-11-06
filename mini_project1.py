import random

# mapping
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# input + random computer choice
you = input("Enter your choice (s for Snake, w for Water, g for Gun): ")
younum = youDict[you]
computer = random.choice([-1, 0, 1])

# show choices
print(f"You chose {reverseDict[younum]}\nComputer chose {reverseDict[computer]}")

# main logic using subtraction
result = computer - younum

if (result == 0):
    print("It's a draw")
elif (result == -2 or result == 1):   #  user wins
    print("You Win!")
else:
    print("You Lose!")
