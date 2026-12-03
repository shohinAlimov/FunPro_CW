FunPro Coursework 2026-27 - Starter Pack
=========================================

We are providing this starter pack to help you get going. Read the coursework
brief first; this pack only gives you the pieces the brief says are provided.

What is inside
--------------
play_human.py      Play the game yourself against the three characters.
                   Do this BEFORE writing any code (brief, step 1).
                   Run:  python play_human.py

demo_match.py      A complete match in one short script. This is your starting
                   point for the engine (brief, step 2). Turn it into the
                   functions payoff() and play_match().
                   Run:  python demo_match.py

characters.py      Detective, Forgiver and Bully - the three provided characters
                   to test against. DO NOT CHANGE THIS FILE.

strategy_loader.py Loads every strategy file in strategies/ into a dictionary
                   {name: function}, which is what run_tournament() takes.
                   DO NOT CHANGE THIS FILE.

strategies/        Put one file per strategy here: saint.py, bandit.py,
                   mirror.py, grudge.py, coin.py and your own strategy.
                   Each file defines a function called strategy(my_moves, their_moves).
                   _template.py shows the shape. Files starting with "_" are ignored.

What you still have to write
----------------------------
Everything else: payoff(), play_match(), the five standard strategies,
run_tournament(), the league table, JSON/CSV files, the menu in main.py
and the Match class. See the brief for the exact names and the order.

Your final zip must still contain characters.py and strategy_loader.py,
unchanged, next to your main.py.
