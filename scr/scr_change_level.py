from typing import Callable
from game.game_config import GameConfig
from game.game import Game

gconf = GameConfig


def change_level(game: Game, instanciate_game: Callable) -> Game:
    level = game.current_level + 1
    game = instanciate_game()
    game.current_level = level
    game.pacgums = game.pacgums

    return game
