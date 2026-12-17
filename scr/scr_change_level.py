from typing import Callable
from game.game_config import GameConfig
from game.game import Game

gconf = GameConfig


def change_level(game: Game, instanciate_game: Callable, maze) -> Game:
    level = game.current_level + 1
    score = gconf.score
    life = gconf.lives
    game = instanciate_game(maze)
    game.current_level = level
    gconf.score = score
    gconf.lives = life
    game.pacgums = game.pacgums

    return game
