import pygame as pg
from .game_config import GameConfig


gconf = GameConfig


class Game():
    def __init__(self, screen: pg.Surface, grid: list) -> None:
        from obj import Pacman
        self.screen = screen
        self.grid = grid
        self.cell = gconf.cell
        self.pacman: Pacman
        self.pacgums: list = []
        self.ghosts: list = []
        self.menu_ui: list = []
        self.pause_ui: list = []
        self.current_level: int = 0

    def draw_maze(self) -> None:
        y: int = gconf.padding_y // 2
        for line in self.grid:
            x: int = gconf.padding_x // 2
            for cell in line:
                if cell == 15:
                    pg.draw.rect(self.screen,
                                 (255, 215, 0),
                                 (x, y, self.cell, self.cell))
                if cell & 1:
                    pg.draw.line(self.screen,
                                 (0, 0, 255),
                                 (x, y),
                                 (x + self.cell, y),
                                 2)
                if cell & 2:
                    pg.draw.line(self.screen,
                                 (0, 0, 255),
                                 (x + self.cell, y),
                                 (x + self.cell, y + self.cell),
                                 2)
                if cell & 4:
                    pg.draw.line(self.screen,
                                 (0, 0, 255),
                                 (x, y + self.cell),
                                 (x + self.cell, y + self.cell),
                                 2)
                if cell & 8:
                    pg.draw.line(self.screen,
                                 (0, 0, 255),
                                 (x, y),
                                 (x, y + self.cell),
                                 2)
                x = x + self.cell

            y = y + self.cell
