import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coords: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            x, y, z = coords.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
