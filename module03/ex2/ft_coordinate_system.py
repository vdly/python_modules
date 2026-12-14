import math


def get_player_pos() -> tuple[float, float, float]:
    prompt = "Enter new coordinates as floats in format 'x,y,z': "

    while True:
        coordinates = input(prompt).split(",")
        try:
            x, y, z = coordinates
        except ValueError:
            print("Invalid syntax")
            continue
        floats: list[float] = []
        for s in coordinates:
            try:
                floats.append(float(s))
            except ValueError as err:
                print(f"Error on parameter '{s}':", err)
                break
        else:
            fx, fy, fz = floats
            return (fx, fy, fz)


def ft_coordinate_system() -> None:
    print("=== Game Coordinates System ===\n")

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print("Got first tuple:", first_pos)
    x1, y1, z1 = first_pos
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    d1 = math.sqrt((0 - x1) ** 2 + (0 - y1) ** 2 + (0 - z1) ** 2)
    print("Distance to center:", round(d1, 4))

    print("\nGets a second set of coordinates")
    second_pos = get_player_pos()
    x2, y2, z2 = second_pos
    d2 = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    print("Distance between the 2 sets of coordinates:", round(d2, 4))


if __name__ == "__main__":
    ft_coordinate_system()
