from game.game_config import GameConfig

gconf: GameConfig = GameConfig()


def get_and_update_highscore() -> None:

    with open(gconf.highscore_filename, "a+") as highscore:
        highscore.seek(0)
        content = highscore.read().strip()
        print(content)
