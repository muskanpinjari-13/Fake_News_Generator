
import random

subjects = [
    "Shahrukh Khan",
    "Virat Kohli",
    "Narendra Modi",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Auto Rickshaw Driver",
    "Rakhi Sawant"
]

actions = [
    "Launches",
    "Cancels",
    "Makes fun of",
    "Declares war on",
    "Orders",
    "Celebrates"
]

places_or_things = [
    "At Red Fort",
    "In Mumbai Local Train",
    "At Ganga Ghat",
    "In a Garden",
    "A Plate of Samosas",
    "Inside Parliament"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    print(subject, action, places_or_thing)

    user_input = input("Do you want another headline? (Yes/No): ")
    if user_input.lower() == "yes":
        print("Generating another headline..." )

    if user_input.lower() == "no":
        break

print("\nThanks for using the Fake News Headline Generator. Have a good day!")
1