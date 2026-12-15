from game import GameConfig

gconf: GameConfig = GameConfig()


def touched_by_ghost(pacman, ghosts: list) -> bool:
    # distance plutot que case : sinon pacman et un fantome peuvent
    # echanger de case dans la meme frame et se traverser
    for ghost in ghosts:
        if ghost.is_edible or ghost.is_eaten:
            continue
        if (abs(ghost.x - pacman.x) < gconf.cell // 2
                and abs(ghost.y - pacman.y) < gconf.cell // 2):
            return True
    return False
