from game import GameConfig

gconf: GameConfig = GameConfig()


def check_pacgums_collision(pacman, pacgums: list):
    for pacgum in pacgums:
        if (
            pacgum.x - gconf.padding_x // 2 == pacman.x
            and pacgum.y - gconf.padding_y // 2 == pacman.y
        ):
            pacgums.remove(pacgum)
            GameConfig.score += pacgum.score
            return pacgum
    return None
