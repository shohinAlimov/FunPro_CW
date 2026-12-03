from characters import CHARACTERS
from strategy_loader import load_strategies

from menu import handle_play_one_match, handle_start_tournament, handle_print_league_table
from style import Style

strategies = load_strategies()
strategies.update(CHARACTERS)

def main():
    
    totals = {}
    
    while True:
        print(f"\n{Style.GREEN}{Style.BOLD}----- Prisoners Dilemma Menu -----{Style.RESET}")
        print("1. Run a tournament")
        print("2. View the league table")
        print("3. Play one match")
        print("4. Quit\n")
        command = input("Choose from 1-4: ").strip()

        if command == "1":    
            totals = handle_start_tournament(strategies)
        elif command == "2":
            handle_print_league_table(totals)
        elif command == "3":
            handle_play_one_match(strategies)
        elif command == "4":
            print(f"{Style.GREEN}{Style.BOLD}Thank you for playing. Goodbye!{Style.RESET}")
            break

if __name__ == "__main__":
    main()  