from collections import defaultdict
from helpers import read_text
from itertools import combinations


def main():
    coord_dict = defaultdict(set)
    for y, l in enumerate(read_text()):
        for x, c in enumerate(l):
            if c == '#':
                coord_dict[y].add(x)

    p1_squares = 0
    for y_val, v in dict(coord_dict).items():
        x_pairs = combinations(v, 2)
        for pair in x_pairs:
            side_length = abs(pair[0] - pair[1])
            bottom_row = coord_dict[side_length + y_val]
            if pair[0] in bottom_row and pair[1] in bottom_row:
                p1_squares += 1

    print(f"p1: {p1_squares}")

    p2_squares = 0
    # Now the dictionary approach kinda sucks ass.
    coord_set = {(x, y) for y, xs in coord_dict.items() for x in xs}
    sides = combinations(coord_set, 2)

    # Example: (1,2), (3,3) if dist is (x, y) then other corners are dist (-y, x) or (-x, y).
    # We'll identify 4x squares if we take both approaches or 2x squares if we only do 1.
    # (Assuming we could keep combinations predictably ordered, which I'm not doing right now)

    for s in sides:
        c_1, c_2 = s
        c_1x, c_1y = c_1
        c_2x, c_2y = c_2
        svx, svy = (c_2x - c_1x, c_2y - c_1y)
        osx, osy = (-svy, svx)
        nosx, nosy = (svy, -svx)
        # Apply above logic.  Issue is combinations are unsorted.  This is not a good solution, but it is quick.
        if c_1x - osx in coord_dict[c_1y - osy] and c_2x - osx in coord_dict[c_2y - osy]:
            p2_squares += 1

        if c_1x - nosx in coord_dict[c_1y - nosy] and c_2x - nosx in coord_dict[c_2y - nosy]:
            p2_squares += 1

    # Divide by 4 to account for quad counting
    print(f"p2: {p2_squares / 4}")


if __name__ == "__main__":
    main()