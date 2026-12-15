import pygame as pg
from mazegenerator import MazeGenerator
from obj import *
from scr import *
from game.game import Game
from game.game_config import GameConfig


gconf: GameConfig = GameConfig()

pg.init()

screen: pg.Surface = pg.display.set_mode((gconf.cell * 20 + gconf.padding_x,
                                          gconf.cell * 20 + gconf.padding_y))
clock: pg.time.Clock = pg.time.Clock()

GHOST_COLORS: list[tuple[int, int, int]] = [(255, 0, 0),
                                            (255, 184, 255),
                                            (0, 255, 255),
                                            (255, 184, 82)]
EDIBLE_GHOST_COLOR: tuple[int, int, int] = (33, 33, 255)
EATEN_GHOST_COLOR: tuple[int, int, int] = (120, 120, 120)
GHOST_RELEASE_DELAY: float = 2.0


def instanciate_game() -> tuple[Game, Pacman]:
    maze = MazeGenerator(size=(gconf.width, gconf.height),
                         seed=gconf.seed)
    maze.generate()
    grid = maze.maze
    game = Game(screen, grid)
    pacman: Pacman = Pacman(grid, screen)
    handler_pacgum: Pacgum = Pacgum(grid, screen)
    game.pacgums = handler_pacgum.instanciate()
    handler_superpacgum: Superpacgum = Superpacgum(grid, screen, game.pacgums)
    handler_superpacgum.instanciate()
    # un fantome dans chaque coin du labyrinthe
    corners: list[tuple[int, int]] = [(0, 0),
                                      (gconf.width - 1, 0),
                                      (0, gconf.height - 1),
                                      (gconf.width - 1, gconf.height - 1)]
    for corner_x, corner_y in corners:
        game.ghosts.append(Ghost(grid, screen, corner_x, corner_y))
    game.menu_ui = instanciate_menu_ui(screen)
    game.pause_ui = instanciate_pause_ui(screen)
    # nouvelle partie : score et vies remis a zero
    GameConfig.score = 0
    GameConfig.lives = gconf.lives

    return game, pacman


def touched_by_ghost(pacman: Pacman, ghosts: list) -> bool:
    pacman_cell: tuple[int, int] = (pacman.x // gconf.cell,
                                    pacman.y // gconf.cell)
    for ghost in ghosts:
        if ghost.is_edible or ghost.is_eaten:
            continue
        if (ghost.x // gconf.cell, ghost.y // gconf.cell) == pacman_cell:
            return True
    return False


def draw_cheat(screen: pg.Surface) -> None:
    cheattxt: TextArea = TextArea(screen,
                                  (screen.get_rect().centerx,
                                   gconf.cell * gconf.height
                                   + gconf.padding_y // 2 + 20),
                                  "CHEAT MODE",
                                  20,
                                  (255, 0, 0),
                                  font="res/Emulogic-zrEw.ttf")
    cheattxt.draw()


def main() -> int:
    game, pacman = instanciate_game()
    pacgums = game.pacgums
    menu_ui = game.menu_ui
    pause_ui = game.pause_ui
    ghosts = game.ghosts
    chrono: Chrono = Chrono()

    running: bool = True
    while running:
        input: int = draw_menu(screen, menu_ui)
        if input == 0:
            ingame: bool = True
            chrono.start()
            while ingame:
                screen.fill((0, 0, 0))
                game.draw_maze()
                eaten_gum = check_pacgums_collision(pacman, pacgums)
                if isinstance(eaten_gum, Superpacgum):
                    for ghost in ghosts:
                        ghost.become_edible(chrono.elapsed())
                draw_hud(screen)
                if pacman.cheat_is_activate:
                    draw_cheat(screen)
                for gum in pacgums:
                    gum.draw()
                pacman.draw((255, 255, 255))
                for ghost, color in zip(ghosts, GHOST_COLORS):
                    if ghost.is_eaten:
                        ghost.draw(EATEN_GHOST_COLOR)
                    elif ghost.is_edible:
                        ghost.draw(EDIBLE_GHOST_COLOR)
                    else:
                        ghost.draw(color)

                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        running = False
                    if event.type == pg.KEYDOWN:
                        if event.key == pg.K_q:
                            ingame = False
                            running = False
                        if event.key == pg.K_c:
                            pacman.cheat_is_activate = (
                                not pacman.cheat_is_activate
                            )
                        if event.key == pg.K_p:
                            chrono.pause()
                            input = draw_pause(screen, pause_ui)
                            if input == 1:
                                draw_score(screen)
                            if input == 2:
                                draw_instructions(screen)
                            if input == 4:
                                game, pacman = instanciate_game()
                                pacgums = game.pacgums
                                menu_ui = game.menu_ui
                                pause_ui = game.pause_ui
                                ghosts = game.ghosts
                                chrono.start()
                            chrono.resume()

                pacman.get_key_direction()  # recupere input et move le pacman
                now: float = chrono.elapsed()
                for ghost in ghosts:
                    was_eaten: bool = ghost.is_eaten
                    ghost.ghost_move((pacman.x, pacman.y), now)
                    if ghost.is_eaten and not was_eaten:
                        GameConfig.score += gconf.points_per_ghost

                if (not pacman.cheat_is_activate
                        and touched_by_ghost(pacman, ghosts)):
                    GameConfig.lives -= 1
                    if GameConfig.lives <= 0:
                        # game over : retour au menu avec une partie neuve
                        game, pacman = instanciate_game()
                        pacgums = game.pacgums
                        menu_ui = game.menu_ui
                        pause_ui = game.pause_ui
                        ghosts = game.ghosts
                        ingame = False
                    else:
                        pacman.respawn()
                        for ghost in ghosts:
                            ghost.respawn(now + GHOST_RELEASE_DELAY)
                clock.tick(60)
                pg.display.flip()

        if input == 1:
            draw_score(screen)
        if input == 2:
            draw_instructions(screen)
        if input == 3:
            running = False
    pg.quit()
    return 0


main()
