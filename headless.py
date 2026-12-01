import random
from game import Game


MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def run_episode(seed):
    rng = random.Random(seed)
    game = Game("maps/level1.txt")
    for step in range(1000):
        d_row, d_col = rng.choice(MOVES)
        game.move(d_row, d_col)
        if game.health <= 0 or game.won:
            break
    return game.won

wins = 0
for seed in range(100):
    if run_episode(seed):
        wins += 1
print(f"Wins: {wins}/100")