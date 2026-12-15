from .obj_entities import Entity
from pygame import key, K_LEFT, K_RIGHT, K_UP, K_DOWN, Surface
from game.game_config import GameConfig


gconf: GameConfig = GameConfig()


class Pacman(Entity):
    def __init__(self, grid: list, screen: Surface) -> None:
        super().__init__(grid=grid, screen=screen)
        self.spawn_x = (
            (gconf.pacman_spawn_x * self.cell_size) + (self.cell_size // 2) + 1
        )
        self.spawn_y = (
            (gconf.pacman_spawn_y * self.cell_size) + (self.cell_size // 2) + 1
        )
        self.x = (
            (gconf.pacman_spawn_x * self.cell_size) + (self.cell_size // 2) + 1
        )
        self.y = (
            (gconf.pacman_spawn_y * self.cell_size) + (self.cell_size // 2) + 1
        )
        self.cheat_is_activate: bool = False

    def respawn(self) -> None:
        self.x = self.spawn_x
        self.y = self.spawn_y
        self.direction = None
        self.wanted_dir = None

    def get_key_direction(self):
        keys = key.get_pressed()
        if keys[K_LEFT]:
            self.wanted_dir = "left"
        if keys[K_RIGHT]:
            self.wanted_dir = "right"
        if keys[K_UP]:
            self.wanted_dir = "up"
        if keys[K_DOWN]:
            self.wanted_dir = "down"

        self.move()
