from game.game_config import GameConfig
import pygame as pg

gconf: GameConfig = GameConfig()


def draw_cheat(screen: pg.Surface) -> None:
    from obj import TextArea

    cheattxt: TextArea = TextArea(
        screen,
        (
            screen.get_rect().centerx,
            gconf.cell * gconf.height + gconf.padding_y // 2 + 20,
        ),
        "CHEAT MODE",
        20,
        (255, 0, 0),
        font="res/Emulogic-zrEw.ttf",
    )
    cheattxt.draw()
