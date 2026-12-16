import pygame as pg
from game.game_config import GameConfig

gconf = GameConfig


def draw_hud(screen: pg.Surface, game) -> None:
    from obj import TextArea

    screen_x: int = gconf.cell * gconf.width + gconf.padding_x
    scoretxt: TextArea = TextArea(
        screen,
        (gconf.padding_x // 2 * 2, 0),
        f"Score: {GameConfig.score}",
        30,
        (255, 255, 255),
        font="res/Emulogic-zrEw.ttf",
    )

    leveltxt: TextArea = TextArea(
        screen,
        (
            gconf.padding_x // 2 * 5,
            screen.get_height() - (gconf.padding_y // 4),
        ),
        f"Level: {game.current_level} / {gconf.levels}",
        20,
        (255, 255, 255),
        font="res/Emulogic-zrEw.ttf",
    )

    for i in range(GameConfig.lives):
        lifetxt: TextArea = TextArea(
            screen,
            (screen_x - gconf.padding_x - i * 35, 10),
            "o",
            30,
            (255, 255, 255),
            font="res/Pacfont-ZEBZ.ttf",
        )
        lifetxt.draw()
        leveltxt.draw()

    scoretxt.draw()
