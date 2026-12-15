from game.game_config import GameConfig
from .obj_gum import Gum
import pygame as pg
import random as rd

gconf: GameConfig = GameConfig()


class Superpacgum(Gum):
    def __init__(self, grid: list[list[int]],
                 screen: pg.Surface, pacgums: list):
        super().__init__(grid=grid, screen=screen)
        self.pacgums: list = pacgums
        self.size: int = 5
        self.score: int = gconf.points_per_super_pacgum
        self.color: tuple[int, int, int] = (255, 255, 255)

    def instanciate(self) -> None:
        row: int = len(self.grid)
        column: int = len(self.grid[0])

        if gconf.rng_super_pacgum:
            rng: int = rd.randrange(row)
            previous: int = rng
            for i in range(0,  len(self.pacgums), row * 3):

                superpacgum: Superpacgum = Superpacgum(self.grid,
                                                       self.screen,
                                                       self.pacgums)

                while (abs(previous - rng) <= column // row // 4):
                    rng: int = rd.randrange(row)
                previous = rng

                try:
                    superpacgum.x = self.pacgums[i + rng].x
                    superpacgum.y = self.pacgums[i + rng].y
                except IndexError:
                    rng = 0
                    superpacgum.x = self.pacgums[i].x
                    superpacgum.y = self.pacgums[i].y
                self.pacgums[i + rng] = superpacgum
        else:
            # un superpacgum dans chaque coin (remplace le pacgum du coin,
            # ou l'ajoute s'il a ete retire aleatoirement)
            padding: int = (gconf.cell // 2) + 1
            corners: list[tuple[int, int]] = [(0, 0), (column - 1, 0),
                                              (0, row - 1),
                                              (column - 1, row - 1)]
            for corner_x, corner_y in corners:
                corner_gum: Superpacgum = Superpacgum(self.grid,
                                                      self.screen,
                                                      self.pacgums)
                corner_gum.x = (corner_x * gconf.cell + padding
                                + gconf.padding_x // 2)
                corner_gum.y = (corner_y * gconf.cell + padding
                                + gconf.padding_y // 2)
                for i, pacgum in enumerate(self.pacgums):
                    if pacgum.x == corner_gum.x and pacgum.y == corner_gum.y:
                        self.pacgums[i] = corner_gum
                        break
                else:
                    self.pacgums.append(corner_gum)
