"""Load every strategy in the strategies/ folder.

Do NOT change this file. The marking script uses this same loader.

Rules for files in strategies/:
  * one strategy per file, e.g. strategies/saint.py
  * the file defines a function called  strategy(my_moves, their_moves)
  * the file name (without .py) becomes the strategy's name
  * files whose names start with "_" (such as _template.py) are ignored

Usage:
    from strategy_loader import load_strategies
    strategies = load_strategies()        # {"saint": <function>, ...}
"""

import importlib.util
import os


def load_strategies(folder="strategies"):
    """Return a dictionary {name: strategy_function} for every valid file in folder.

    A file that cannot be loaded, or has no function called strategy,
    is skipped with a message instead of crashing the program.
    """
    strategies = {}
    if not os.path.isdir(folder):
        print(f"Strategy folder '{folder}' not found.")
        return strategies

    for file_name in sorted(os.listdir(folder)):
        if not file_name.endswith(".py") or file_name.startswith("_"):
            continue
        name = file_name[:-3]
        path = os.path.join(folder, file_name)
        try:
            spec = importlib.util.spec_from_file_location("strategy_" + name, path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        except Exception as error:
            print(f"Skipped {file_name}: could not load it ({error}).")
            continue
        function = getattr(module, "strategy", None)
        if not callable(function):
            print(f"Skipped {file_name}: no function called strategy.")
            continue
        strategies[name] = function
    return strategies


if __name__ == "__main__":
    loaded = load_strategies()
    print(f"Loaded {len(loaded)} strategies: {', '.join(loaded) or 'none'}")
