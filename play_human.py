"""Play the Prisoner's Dilemma yourself against one of the provided characters.

Run it with:  python play_human.py

Try every character. Before you write any code, make sure you understand
why each one scores the way it does against you.
"""

from characters import CHARACTERS

ROUNDS = 10
POINTS = {("C", "C"): 3, ("C", "D"): 0, ("D", "C"): 5, ("D", "D"): 1}


def choose_opponent():
    """Ask the player to pick a character and return (name, function)."""
    names = list(CHARACTERS)
    for number, name in enumerate(names, start=1):
        print(f"  {number}. {name}")
    while True:
        answer = input("Choose your opponent (number): ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(names):
            name = names[int(answer) - 1]
            return name, CHARACTERS[name]
        print("Please type one of the numbers above.")


def ask_move(round_number):
    """Ask the player for C or D until they type a valid move."""
    while True:
        move = input(f"Round {round_number} - your move (C/D): ").strip().upper()
        if move in ("C", "D"):
            return move
        print("Type C to cooperate or D to defect.")


def main():
    """Play one match of ROUNDS rounds between the human and a character."""
    print("The Prisoner's Dilemma - you against a character\n")
    print("Points: both C = 3 each | both D = 1 each | D against C = 5 for D, 0 for C\n")
    name, opponent = choose_opponent()
    your_moves, their_moves = [], []
    your_score = their_score = 0

    for round_number in range(1, ROUNDS + 1):
        their_move = opponent(their_moves.copy(), your_moves.copy())
        your_move = ask_move(round_number)
        your_points = POINTS[(your_move, their_move)]
        their_points = POINTS[(their_move, your_move)]
        your_score += your_points
        their_score += their_points
        your_moves.append(your_move)
        their_moves.append(their_move)
        print(f"   You: {your_move}  {name}: {their_move}   "
              f"(+{your_points} / +{their_points})   Score {your_score} : {their_score}\n")

    print(f"Final score - You {your_score} : {their_score} {name}")
    print("Your moves:   " + " ".join(your_moves))
    print(f"{name}'s moves: " + " ".join(their_moves))


if __name__ == "__main__":
    main()
