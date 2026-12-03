import random

def strategy(my_moves, their_moves):
    """Nice, retaliating strategy: starts with C, retaliates after a
    defection, forgives randomly 10% of the time, keeps defecting when
    an opponent cooperates right after two of my defections (exploits
    opponents that back down), and defects against an opponent who has
    not cooperated for 5 rounds."""

    if len(their_moves) == 0:
        return "C"
    
    elif len(their_moves) > 5 and "C" not in their_moves[-5:]:
        return "D"

    elif len(my_moves) >= 2 and my_moves[-2] == "D" and my_moves[-1] == "D" and their_moves[-1]=="C":
        return "D"
    
    elif their_moves[-1] == "D":
   
        if random.random() < 0.1:
            return "C"
        
        return "D"

    

    return "C"