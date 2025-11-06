import random

subjects=[
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitaraman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Mr. Narendra Modi",
    "Auto Rikshaw Driver from Delhi"
]
 
actions=[
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things=[
    "at Red Fort",
    "in Mumbai Local Train",
    "a plate of samosa",
    "inside Parliament",
    "at Ganga ghat",
    "during IPL Match",
    "at India Gate"
]

# start the headline generation loop

while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    places_or_thing=random.choice(places_or_things)

    headline=f"BREAKING NEWS: {subject} {action} {places_or_thing}"
    print("\n"+headline)

    user_input=input("\n Do you want another headline!!(yes/no):").strip().lower
    
    if user_input == "no":
        break
    print("\n Thanks for using Fake News Headline Generator .Have a fun day") 







