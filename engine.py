"""A complete Prisoner's Dilemma match in one short script.

Run it with:  python demo_match.py

This is your starting point, not your solution. Everything here is written
in one block. Your coursework turns it into proper functions:
payoff(), play_match(), your strategies in strategies/, and so on.
"""

from style import Style

class Match:
    def __init__(self, strategy_a, strategy_b, rounds):
        self.strategy_a = strategy_a
        self.strategy_b = strategy_b
        self.rounds = rounds
        self.history_a = []      # moves played so far by player A
        self.history_b = []      # moves played so far by player B
        self.score_a = 0
        self.score_b = 0

        
    def play(self):
        """ function starts the game between two selected strategies """
        for _ in range(1, self.rounds + 1):
            move_a = self.strategy_a(self.history_a.copy(), self.history_b.copy())
            move_b = self.strategy_b(self.history_b.copy(), self.history_a.copy())
                        
            points_a = payoff(move_a, move_b)
            points_b = payoff(move_b, move_a)

            self.score_a += points_a
            self.score_b += points_b
            self.history_a.append(move_a)
            self.history_b.append(move_b)

        return self.score_a, self.score_b
        
# Points for (my move, their move): what I get.
POINTS = {("C", "C"): 3, ("C", "D"): 0, ("D", "C"): 5, ("D", "D"): 1}

def payoff(my_move, their_move):
    """Returns the points, using dictionary"""
    return POINTS[(my_move, their_move)]

def play_match(strategy_a, strategy_b, rounds):
    """Play one match using Match class and return (score_a, score_b)."""
    match = Match(strategy_a, strategy_b, rounds)
    return match.play()

def run_tournament(strategies, rounds):
    """Start playing with each other, tournament"""
    totals = {}

    for name in strategies:
        totals[name] = 0

    names = list(strategies)

    for i in range(len(names)): # i = 0 names[0]
        for j in range(i + 1, len(names)): # 1, 6 --- j = 1, j = 2
            name_a = names[i] # name[0]
            name_b = names[j] # name[1], name[2]
            score_a, score_b = play_match(strategies[name_a], strategies[name_b], rounds)
            totals[name_a] += score_a
            totals[name_b] += score_b

    return totals

def print_league_table(totals):
    """Print the totals as a league table, ranked from highest to lowest."""
    if isinstance(totals, dict):
        rows = totals.get("league_table", [])
        totals = [(row["name"], row["score"]) for row in rows]
        
    ranking = sorted(totals, key=lambda pair: (-pair[1], pair[0]))
    place = 1
    print(f"{Style.BOLD}{Style.GREEN}----- Prisoners Dilemma League Table -----{Style.RESET}")
    print(f"{Style.BOLD}{Style.CYAN}{"#":2} {"Strategy Name":15} {"Score"}{Style.RESET}")
    for name, score in ranking:
        print(f"{place}. {name.capitalize():15} {score}")
        place += 1