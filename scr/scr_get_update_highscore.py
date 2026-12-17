from game.game_config import GameConfig

gconf = GameConfig()


def lire_scores() -> dict[str, int]:
    scores: dict[str, int] = {}
    try:
        with open(
            gconf.highscore_filename, "r", encoding="utf-8"
        ) as highscore:
            for line in highscore:
                nom, score = line.rsplit(":", 1)
                scores[nom.strip()] = int(score)
    except FileNotFoundError:
        pass
    return scores


def get_and_update_highscore(nom: str) -> dict[str, int]:
    scores = lire_scores()

    scores[nom] = max(gconf.score, scores.get(nom, gconf.score))

    scores = dict(
        sorted(scores.items(), key=lambda item: item[1], reverse=True)[:10]
    )

    with open(gconf.highscore_filename, "w", encoding="utf-8") as highscore:
        for player, score in scores.items():
            highscore.write(f"{player}: {score}\n")

    return scores
