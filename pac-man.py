import pygame as pg
from mazegenerator import MazeGenerator
from obj import *
from scr import *
from game.game import Game
from game.game_config import GameConfig


gconf = GameConfig

pg.init()

screen: pg.Surface = pg.display.set_mode(
    (
        gconf.cell * gconf.width + gconf.padding_x,
        gconf.cell * gconf.height + gconf.padding_y,
    )
)
clock: pg.time.Clock = pg.time.Clock()

GHOST_COLORS: list[tuple[int, int, int]] = [
    (255, 0, 0),
    (255, 184, 255),
    (0, 255, 255),
    (255, 184, 82),
]
EDIBLE_GHOST_COLOR: tuple[int, int, int] = (33, 33, 255)
EATEN_GHOST_COLOR: tuple[int, int, int] = (120, 120, 120)
GHOST_RELEASE_DELAY: float = 2.0

maze = MazeGenerator(size=(gconf.width, gconf.height), seed=gconf.seed)
i: int = 0


def instanciate_game(maze: MazeGenerator) -> Game:
    global i
    i += 1
    maze.generate(gconf.seed + i)
    grid = maze.maze
    game = Game(screen, grid)
    game.pacman = Pacman(grid, screen)
    handler_pacgum: Pacgum = Pacgum(grid, screen)
    game.pacgums = handler_pacgum.instanciate()
    handler_superpacgum: Superpacgum = Superpacgum(grid, screen, game.pacgums)
    handler_superpacgum.instanciate()
    corners: list[tuple[int, int]] = [
        (0, 0),
        (gconf.width - 1, 0),
        (0, gconf.height - 1),
        (gconf.width - 1, gconf.height - 1),
    ]
    for corner_x, corner_y in corners:
        game.ghosts.append(Ghost(grid, screen, corner_x, corner_y))
    game.menu_ui = instanciate_menu_ui(screen)
    game.pause_ui = instanciate_pause_ui(screen)
    GameConfig.score = 0
    GameConfig.lives = gconf.lives
    return game


def main() -> int:
    game = instanciate_game(maze)
    menu_ui = game.menu_ui
    pause_ui = game.pause_ui
    chrono: Chrono = Chrono()

    running: bool = True
    while running:
        input: int = draw_menu(screen, menu_ui)
        if input == 0:
            ingame: bool = True
            chrono.start()
            while ingame:
                if is_win(game.pacgums):
                    if game.current_level == gconf.levels:
                        return 0
                    game = change_level(game, instanciate_game, maze)

                screen.fill((0, 0, 0))
                game.draw_maze()
                eaten_gum = check_pacgums_collision(game.pacman, game.pacgums)
                draw_hud(screen, game)
                if isinstance(eaten_gum, Superpacgum):
                    for ghost in game.ghosts:
                        ghost.become_edible(chrono.elapsed())
                if game.pacman.cheat_is_activate:
                    draw_cheat(screen)
                for gum in game.pacgums:
                    gum.draw()
                game.pacman.draw((255, 255, 255))
                for ghost, color in zip(game.ghosts, GHOST_COLORS):
                    if ghost.is_eaten:
                        ghost.draw(EATEN_GHOST_COLOR)
                    elif ghost.is_edible:
                        time_left: float = ghost.edible_until - chrono.elapsed()
                        if time_left < 2.0 and int(time_left * 4) % 2 == 0:
                            ghost.draw((255, 255, 255))
                        else:
                            ghost.draw(EDIBLE_GHOST_COLOR)
                    else:
                        ghost.draw(color)

                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        ingame = False
                        running = False
                    if event.type == pg.KEYDOWN:
                        if event.key == pg.K_q:
                            ingame = False
                            running = False
                        if event.key == pg.K_c:
                            game.pacman.cheat_is_activate = (
                                not game.pacman.cheat_is_activate
                            )
                        if event.key == pg.K_p:
                            chrono.pause()
                            pause_input: int = draw_pause(screen, pause_ui)
                            if pause_input == 1:
                                draw_score(screen)
                            if pause_input == 2:
                                draw_instructions(screen)
                            if pause_input == 4:
                                global i
                                i = 0
                                game = instanciate_game(maze)
                                game.pacgums = game.pacgums
                                menu_ui = game.menu_ui
                                pause_ui = game.pause_ui
                                ghosts = game.ghosts
                                chrono.start()
                            chrono.resume()

                game.pacman.get_key_direction()
                now: float = chrono.elapsed()
                for ghost in game.ghosts:
                    was_eaten: bool = ghost.is_eaten
                    ghost.ghost_move((game.pacman.x, game.pacman.y), now)
                    if ghost.is_eaten and not was_eaten:
                        GameConfig.score += gconf.points_per_ghost

                if not game.pacman.cheat_is_activate and touched_by_ghost(
                    game.pacman, game.ghosts
                ):
                    GameConfig.lives -= 1
                    if GameConfig.lives <= 0:
                        name = display_game_over(screen)
                        if name:
                            get_and_update_highscore(name)
                        game = instanciate_game(maze)
                        game.pacgums = game.pacgums
                        menu_ui = game.menu_ui
                        pause_ui = game.pause_ui
                        ghosts = game.ghosts
                        ingame = False
                    else:
                        game.pacman.respawn()
                        for ghost in game.ghosts:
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
