from game import GameConfig

gconf: GameConfig = GameConfig()


def check_pacgums_collision(pacman, pacgums: list):
    """Mange le pacgum sous pacman et le renvoie (None si aucun)."""
    for pacgum in pacgums:
        if pacgum.x - gconf.padding_x // 2 == pacman.x and pacgum.y - gconf.padding_y // 2 == pacman.y:
            pacgums.remove(pacgum)
            GameConfig.score += pacgum.score
            return pacgum
    return None
