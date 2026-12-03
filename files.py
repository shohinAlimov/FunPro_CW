import json
import csv
from style import Style

def save_table(totals, filename="league_table.json"):
    """Saves the table into the file league_table.json"""
    league_table = []

    for rank, (name, score) in enumerate(totals, 1):
        league_table.append({
            "rank":rank,
            "name":name,
            "score":score
        })

    with open(filename, "w") as f:
        json.dump({"league_table":league_table}, f, indent=2) 

def load_table(filename="league_table.json"):
    """Load the league table. return {} if the file is missing or corrupt."""
    try:
        with open(filename, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print(f"{Style.RED}{Style.BOLD}-----> The saved table is corrupt and was ignored.<----- {Style.RESET}")
        return {}
    except not isinstance(data,dict):
        print(f"{Style.RED}{Style.BOLD}The saved table has a wrong format and was ignored.{Style.RESET}")
        return {}
    return data

def save_matches():
    """ Saves single mathc results in the file csv"""
    