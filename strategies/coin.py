import random

def strategy(my_moves, their_moves):
    """Chooses C or D with equal probability, using random."""
    return random.choice(["D", "C"])