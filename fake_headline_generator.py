# 1- import random module
import random

# 2- create subjects
subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitaraman",
    "Rohit Sharma",
    "Amitabh Bachchan",
    "Auto rikshwa driver from 'Delhi'",
    "Prime Minister Modi"
]

actions = [
    "launches",
    "dances with",
    "declared war",
    "eats in",
    "orders",
    "slap a man ",
    "sang a song with",
]

places_or_things =[
    "India Gate",
    "Monkeys",
    "Pakistan",
    "Taj Hotel",
    "ban KBC",
    "on his bum",
    "Italy Prime Minister Melony",
]

# 3- start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {places_or_thing}"

  
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

# print goodbye msg
print("\nThanks for using the fake news headline generator!, have a good day 😄")