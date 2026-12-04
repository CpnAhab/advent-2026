from collections import defaultdict
from helpers import read_text


def main():
    rows = read_text()
    p1 = 0
    for r in rows:
        p1 += calculate_row_cycle(r)
    print(f"p1: {p1}")

    print(f"p2: {calculate_row_cycle(''.join(rows))}")


def calculate_row_cycle(row: str) -> int:
    char_positions = defaultdict(set)
    for i, c in enumerate(row):
        if c != '?':
            char_positions[c].add(i)

    for cycle in range(1, len(row)+1):
        unique_positions = list()
        for v in dict(char_positions).values():
            char_pos_set = {c % cycle for c in v}
            unique_positions.extend(list(char_pos_set))
        if len(list(unique_positions)) == len(set(unique_positions)):
            # Should always return for len(row)
            return cycle
    print(f"couldn't find cycle for {row}")

if __name__ == "__main__":
    main()