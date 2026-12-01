import random
from game import Game


MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

game = Game("maps/level1.txt")
for step in range(1000):
    d_row, d_col = random.choice(MOVES)
    game.move(d_row, d_col)
    if game.health <= 0:
        print(f"Died at step {step}")
        break
    if game.won:
        print(f"Won at step {step}")
        break

print(f"Position: ({game.player_row}, {game.player_col}), health: {game.health}, key: {game.has_key}")