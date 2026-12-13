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
        try:
            return (float(x.strip()), float(y.strip()), float(z.strip()))
        except ValueError as e:
            param: str = str(e).split("'")[1]
            print(f"Error on parameter '{param}': {e}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===", end="\n\n")
    try:
        print("Get a first set of coordinates")
        tup: tuple[float, float, float] = get_player_pos()
        print(f"Got a first tuple: {tup}")
        print(f"It includes: X={tup[0]}, Y={tup[1]}, Z={tup[2]}")

        center_distance: float = math.sqrt(
            tup[0] * tup[0] + tup[1] * tup[1] + tup[2] * tup[2]
        )
        print(f"Distance to center: {center_distance:.4f}")

        print("\nGet a second set of coordinates")
        tup_2: tuple[float, float, float] = get_player_pos()
        dx: float = tup_2[0] - tup[0]
        dy: float = tup_2[1] - tup[1]
        dz: float = tup_2[2] - tup[2]
        distance: float = math.sqrt(dx * dx + dy * dy + dz * dz)
        print(f"Distance between the 2 sets of coordinates: {distance:.4f}")
    except (KeyboardInterrupt, EOFError):
        print("\nInput interrupted, exiting.")
