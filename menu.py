from engine import print_league_table, run_tournament, play_match
from style import Style
from files import save_table, load_table

def handle_start_tournament(strategies):
    """Helper function, that checks the user's rounds input, and makes the code in main.py cleaner"""
    rounds = int(input("Select how many rounds you want to play: "))
    totals = run_tournament(strategies, rounds)
    totals = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))    
    
    print(f"\n{Style.BOLD}{Style.GREEN}----- Top 3 characters: (If you want to see all matches, enter 2) -----{Style.RESET}")
    for rank, (name, score) in enumerate(totals[:3], 1):
        print(f"{rank}. {name} - {score}")
        
    save_table(totals)

    return totals

def handle_print_league_table(totals):
    """Helper function, that prints the league table, and makes the code in main.py cleaner"""
    totals = load_table()
    
    if len(totals) > 0:
        print_league_table(totals)
    else:
        print(f"{Style.RED}You didn't start the tournament yet. (Please enter 1 to start) {Style.RESET}")

def handle_play_one_match(strategies):
    """Helper function, that organizes one match between 2 strategies, and makes the code in main.py cleaner"""
    print(f"{Style.GREEN}{Style.BOLD}----- List of the strategies: -----{Style.RESET}")
    strategies = dict(sorted(strategies.items(), key=lambda item: item[0].casefold()))

    for num, strategy in enumerate(strategies, 1):
        print(f"{num}. {strategy.capitalize()}")

    name1 = check_input(strategies, f"Select the first strategy (1-{len(strategies)}): ")
    name2 = check_input(strategies, f"Select the second strategy (1-{len(strategies)}): ")
    
    while name1 == name2:
        print(f"{Style.RED}{Style.BOLD}-----> You can NOT select two identical strategies to play with. Select another one. <-----{Style.RESET}")
        name2 = check_input(strategies, f"Select the second strategy (1-{len(strategies)}): ")

    rounds = int(input("Select how many rounds you want to play: "))
    score1, score2 = play_match(strategies[name1], strategies[name2], rounds)
    print(f"\n{Style.GREEN}{Style.BOLD}----- Results -----{Style.RESET}")
    names = [(name1, score1), (name2, score2)]
    names.sort(key=lambda x: x[0])

    if score1 != score2:
        for place, (name, score) in enumerate(names, 1):    
            print(f"{place}. {name} {score}")
    else:
        print(f"Draw: {name1} {score1}, {name2} {score2}")

def check_input(strategies, prompt):
    """Helps to check input in the handle_play_one_match"""
    names = list(strategies)

    while True:
        text = input(prompt).strip()

        if text.isdigit() and 1<=int(text)<=len(names):
            return names[int(text)-1]
        print(f"{Style.RED}{Style.BOLD}-----> Please type a number from 1 to {len(names)} <-----{Style.RESET}")