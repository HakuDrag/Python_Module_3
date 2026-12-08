import math


def get_distance_formula(
    t1: tuple[float, float, float], t2: tuple[float, float, float]
) -> float:
    x1, y1, z1 = t1
    x2, y2, z2 = t2
    form = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    return form


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z':")
        try:
            x, y, z = raw.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        coords: list[float] = []
        error = False
        for p in (x, y, z):
            try:
                coords.append(float(p))
            except ValueError as e:
                print(f"Error on parameter '{p}': {e}")
                error = True
                break
        if error:
            continue
        return (coords[0], coords[1], coords[2])


def player_pos_show() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    x1, y1, z1 = get_player_pos()
    print(f"Got a first tuple: ({x1}, {y1}, {z1})")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    print(
        f"Distance to center: "
        f"{round(get_distance_formula((x1, y1, z1), (0.0, 0.0, 0.0)))}\n"
    )
    print("Get a second set of coordinates")
    x2, y2, z2 = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(get_distance_formula((x1, y1, z1), (x2, y2, z2)))}"
    )


if __name__ == "__main__":
    player_pos_show()
