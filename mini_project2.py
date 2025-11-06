import random

'''1 for snake 
-1 for water 
0 for gun
'''
computer = random.choice([-1, 0, 1])  #random.choice takes a list of tuples

you = input("Enter your choice (s for Snake, w for Water, g for Gun): ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# convert user input into numeric value
younum = youDict[you]

# by now we have two numbers 

print(f"You chose {reverseDict[younum]}\nComputer chose {reverseDict[computer]}")

if (computer == younum):  # when comparing the numeric values
    print("It's a draw")
else:
    if (computer == -1 and younum == 1):   # water vs snake
        print("You Win!")

    elif (computer == -1 and younum == 0):  # water vs gun
        print("You Lose!")

    elif (computer == 1 and younum == -1):  # snake vs water
        print("You Lose!")

    elif (computer == 1 and younum == 0):   # snake vs gun
        print("You Win!")

    elif (computer == 0 and younum == -1):  # gun vs water
        print("You Win!")

    elif (computer == 0 and younum == 1):   # gun vs snake
        print("You Lose!")

    else:  # error handling
        print("Something went wrong")




        # see the [computer - younum] also from PROJECT 1_SHORTEND.py 

      