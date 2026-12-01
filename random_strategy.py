import random


def choose_action(view):
    actions=["fold", "call", "raise"]
    return random.choice(actions)