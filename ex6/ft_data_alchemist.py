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
