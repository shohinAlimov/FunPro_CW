"""Template for a strategy file. Copy it, rename the copy (e.g. my_strategy.py)
and write your own logic. Files starting with "_" are ignored by the loader.

The three rules (WOJ rejects a strategy that breaks any of them):
  1. It is a function, not a class.
  2. No global variables and no module-level state: everything it knows
     comes from the two lists. For randomness, use the random module only.
  3. It returns exactly "C" or "D", nothing else, ever.
"""


def strategy(my_moves, their_moves):
    """Decide the next move from the moves played so far.

    my_moves    -- list of "C"/"D" you have played so far (empty in round 1)
    their_moves -- list of "C"/"D" your opponent has played so far
    """
    return "C"
