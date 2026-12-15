from game import GameConfig

gconf: GameConfig = GameConfig()


def touched_by_ghost(pacman, ghosts: list) -> bool:
    pacman_cell: tuple[int, int] = (
        pacman.x // gconf.cell,
        pacman.y // gconf.cell,
    )
    for ghost in ghosts:
        if ghost.is_edible or ghost.is_eaten:
            continue
        if (ghost.x // gconf.cell, ghost.y // gconf.cell) == pacman_cell:
            return True
    return False
