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
