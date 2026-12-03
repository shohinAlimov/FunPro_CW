"""The three provided characters for the FunPro Prisoner's Dilemma coursework.

Do NOT change this file. The class tournament on WOJ and the marking script
use exactly these versions, so you should test against exactly these too.

Every character follows the strategy signature:
    strategy(my_moves, their_moves) -> "C" or "D"
where my_moves and their_moves are lists of the moves played so far.
"""


def detective(my_moves, their_moves):
    """Probe with C, D, C, C. If the opponent punished it (defected at any
    point during the probe), play Mirror from then on; otherwise defect forever."""
    probe = ["C", "D", "C", "C"]
    round_number = len(my_moves)
    if round_number < len(probe):
        return probe[round_number]
    if "D" in their_moves[:len(probe)]:
        return their_moves[-1]          # Mirror: copy their last move
    return "D"


def forgiver(my_moves, their_moves):
    """Like Mirror, but only retaliate after two betrayals in a row."""
    if len(their_moves) >= 2 and their_moves[-1] == "D" and their_moves[-2] == "D":
        return "D"
    return "C"


def bully(my_moves, their_moves):
    """Defect by default; back down (cooperate) after being punished twice in a row."""
    if len(their_moves) >= 2 and their_moves[-1] == "D" and their_moves[-2] == "D":
        return "C"
    return "D"


# Handy for testing: {name: function}, the same shape run_tournament() expects.
CHARACTERS = {
    "detective": detective,
    "forgiver": forgiver,
    "bully": bully,
}
