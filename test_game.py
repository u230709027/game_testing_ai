from game import Game

def test_player_starts_at_s():
    game = Game("maps/level1.txt")
    assert game.player_row == 1
    assert game.player_col == 1


def test_wall_blocks_player():
    game = Game("maps/level1.txt")
    game.move(0, -1)
    assert game.player_col == 1


def test_player_moves_right():
    game = Game("maps/level1.txt")
    game.move(0, 1)
    assert game.player_col == 2


def test_door_blocks_without_key():
    game = Game("maps/level1.txt")
    game.player_row = 8
    game.player_col = 14
    game.move(1, 0)
    assert game.player_row == 8


def test_key_is_picked_up():
    game = Game("maps/level1.txt")
    game.player_row = 5
    game.player_col = 8
    game.move(0, 1)
    assert game.has_key == True