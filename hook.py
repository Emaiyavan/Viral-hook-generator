import random

hooks = [
    "Nobody tells you this about {t}...",
    "I tried {t} for 30 days. Here's what happened.",
    "Stop doing {t} like this.",
    "In this world, {t} changes everything.",
    "3 secrets about {t} nobody shares.",
    "You've been doing {t} wrong.",
    "This {t} story will give you chills.",
    "The truth about {t} no one talks about.",
    "What if {t} was never meant to be easy?",
]

t = input("Topic: ")
for h in random.sample(hooks, 5):
    print("-", h.format(t=t))
