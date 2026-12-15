import pygame as pg
from game.game_config import GameConfig

gconf: GameConfig = GameConfig()

def draw_hud(screen: pg.Surface) -> None:
    from obj import TextArea
    screen_x: int =  gconf.cell * 20 + gconf.padding_x
    scoretxt: TextArea = TextArea(screen,
                                  (gconf.padding_x // 2 * 2, 0),
                                  f"Score: {GameConfig.score}",
                                  30,
                                  (255, 255, 255),
                                  font="res/Emulogic-zrEw.ttf")

    for i in range(GameConfig.lives):
        lifetxt: TextArea = TextArea(screen,
                                      (screen_x - gconf.padding_x - i * 35, 0),
                                      "O",
                                      30,
                                      (255, 255, 255),
                                      font="res/Pacfont-ZEBZ.ttf")
        lifetxt.draw()

    print(GameConfig.score)

    scoretxt.draw()
    '''
    for i in range(4):
        rect: pg.Rect = pg.Rect(((gconf.padding_x // 2) + (i * 200), 0), (150, 50))
    
        pg.draw.rect(screen,
                 (255, 255, 255),
                 rect,
                 3,
                 10)
        '''
