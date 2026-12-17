import pygame as pg
from game.game_config import GameConfig


gconf: GameConfig = GameConfig()


def display_game_over(screen: pg.Screen) -> str | None:
    from obj import TextArea

    user_text: str = ""
    screen_height = screen.get_height()
    screen_width = screen.get_width()

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.event.post(event)
                return None
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_BACKSPACE:
                    user_text = user_text[:-1]
                elif event.key == pg.K_RETURN:
                    return user_text
                elif len(user_text) <= 10:
                    if event.unicode.isalnum():
                        user_text += event.unicode

            screen.fill((0, 0, 0))

            TextArea(
                screen,
                (screen_width // 2, 50),
                "Game Over!",
                50,
                (255, 0, 0),
                font="res/Emulogic-zrEw.ttf",
            ).draw()

            TextArea(
                screen,
                (screen_width // 2, screen_height // 4),
                f"Your score is : {gconf.score}",
                30,
                (255, 255, 0),
                font="res/Emulogic-zrEw.ttf",
            ).draw()

            TextArea(
                screen,
                (screen_width // 2, screen_height // 2.5),
                "Write your name:",
                20,
                (255, 255, 255),
                font="res/Emulogic-zrEw.ttf",
            ).draw()

            TextArea(
                screen,
                (screen_width // 2, screen_height // 2),
                user_text,
                30,
                (255, 255, 255),
                font="res/Emulogic-zrEw.ttf",
            ).draw()
            pg.display.flip()
