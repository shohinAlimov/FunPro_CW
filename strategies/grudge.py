def strategy(my_moves, their_moves):
    """Cooperates until betrayed once, then defects forever."""
    if "D" in their_moves:
        return "D"
    return "C"