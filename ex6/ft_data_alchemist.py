import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===", end="\n\n")
    players: list[str] = [
        "Alice", "bob", "Charlie", "dylan", "Emma",
        "Gregory", "john", "kevin", "Liam"
    ]
    print(f"Initial list of players: {players}")
    players_capitalize: list[str] = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {players_capitalize}")
    players_capitalized: list[str] = [
        player for player in players
        if player == player.capitalize()
    ]
    print(f"New list of capitalized names only: {players_capitalized}",
          end="\n\n")
    score_dict: dict[str, int] = {
        player: random.randint(0, 1000)
        for player in players_capitalize
    }
    print(f"Score dict: {score_dict}")
    score_sum: int = sum(score_dict.values())
    average: float = round(score_sum / len(score_dict), 2)
    print(f"Score average is {average}")
    high_score: dict[str, int] = {
        player: score
        for player, score in score_dict.items()
        if score > average
    }
    print(f"High scores: {high_score}")
