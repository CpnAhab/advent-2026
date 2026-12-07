from collections import deque
from helpers import read_text


def main():
    connections = {}
    for l in read_text():
        node, connected = l.split('-')
        connected = [int(c) for c in connected.split(',')]
        connections.setdefault(int(node), set()).update(connected)
        for c in connected:
            connections.setdefault(c, set()).add(int(node))

    corners, edges, inside = deque(), deque(), deque()
    for k, v in connections.items():
        if len(v) == 2:
            corners.append(k)
        elif len(v) == 3:
            edges.append(k)
        elif len(v) == 4:
            inside.append(k)
        else:
            print(f"Something has gone horribly wrong with {k}: {v}")

    light_grid = []
    light_grid.append(create_first_row(corners, edges, connections))
    while next_row := create_next_row(light_grid, corners, edges, inside, connections):
        light_grid.append(next_row)

    print(f"p1: {light_grid[len(light_grid) // 2][len(light_grid) // 2]}")

    for y, r in enumerate(light_grid):
        for x, v in enumerate(r):
            if v == 1:
                print(f"1: {x}, {y}")
            if v == 2:
                print(f"2: {x}, {y}")
            if v == 3:
                print(f"3: {x}, {y}")
            if v == 2026:
                print(f"2026: {x}, {y}")

    print(f"p2 worked out by hand: (39,40)")


def create_first_row(corners: deque, edges: deque, connections: dict[int, set]) -> list:
    curr_val = corners.pop()
    first_row = [curr_val]

    while True:
        val_found = False
        for n in connections[curr_val]:
            if n in edges:
                first_row.append(n)
                edges.remove(n)
                curr_val = n
                val_found = True
                break
        if not val_found:
            for n in connections[curr_val]:
                if n in corners:
                    first_row.append(n)
                    corners.remove(n)
                    val_found = True
                    break
            if val_found:
                break
            print(f"Something horrible has happened with {curr_val}")
            break
    return first_row


def create_next_row(light_grid: list[list[int]], corners: deque, edges: deque, inside: deque, connections: dict[int, set]) -> list:
    if len(corners) + len(edges) == len(light_grid[-1]):  # could also check len(inside) == 0.
        return create_last_row(light_grid, corners, edges, connections)

    prev_row = light_grid[-1]
    curr_row = []

    for n in connections[prev_row[0]]:
        if n in edges:
            curr_row.append(n)
            edges.remove(n)

    for v in prev_row[1:-1]:
        for i in connections[v]:
            if i in inside and i in connections[curr_row[-1]]:
                curr_row.append(i)
                inside.remove(i)

    for n in connections[prev_row[-1]]:
        if n in edges:
            curr_row.append(n)
            edges.remove(n)

    return curr_row


def create_last_row(light_grid: list[list[int]], corners: deque, edges: deque, connections: dict[int, set]) -> list:
    prev_row = light_grid[-1]
    last_row = []
    for n in connections[prev_row[0]]:
        if n in corners:
            last_row.append(n)
            corners.remove(n)

    for v in prev_row[1:-1]:
        for e in connections[v]:
            if e in edges and e in connections[last_row[-1]]:
                last_row.append(e)
                edges.remove(e)

    last_row.append(corners[0])
    return last_row



if __name__ == "__main__":
    main()