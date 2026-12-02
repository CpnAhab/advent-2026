from collections import Counter
from helpers import read_text


WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
WAYPOINTS_OPTIMAL = ["r", "v", "b", "g", "y", "o"]

def main(text_input: str) -> int:
    directions = list(text_input)
    i = 0
    sum = 0
    sum += calculate_distance('r', directions[0])
    while i < (len(directions) - 1):
        sum += calculate_distance(directions[i], directions[i+1])
        i += 1
    return sum


def part_two(text_input: str) -> int:
    # This is all stupid, we just need to count how many options and how many are missing.
    #   (and account for the end of the 'optimum path')
    if len(text_input) == 0:
        return 0

    position_counter = Counter()
    for l in list(text_input):
        position_counter[l] += 1

    sum = 1
    for val in WAYPOINTS_OPTIMAL:
        sum -= 1
        if position_counter[val] == 0:
            continue
        else:
            sum += (position_counter[val] * 6)

    for i in WAYPOINTS_OPTIMAL[::-1]:
        if position_counter[i] == 0:
            sum += 1
        else:
            break

    # Correct implementation:
    unique_waypoints = set(text_input)
    sum_two = len(text_input) * 6 - len(WAYPOINTS) + 1
    for j in WAYPOINTS_OPTIMAL[::-1]:
        if j not in unique_waypoints:
            sum_two += 1
        else:
            break
    print(f"easy answer: {sum_two}")
    return sum


def calculate_distance(start: str, end: str) -> int:
    # Like 87 calls, which is a constant number of calls so we're good ^^
    start_index = WAYPOINTS.index(start)
    end_index = WAYPOINTS.index(end)

    differential = end_index - start_index

    if differential > 0:
        return differential
    else:
        return len(WAYPOINTS) + differential


if __name__ == "__main__":
    text_input = read_text()[0]
    print(main(text_input))
    print(part_two(text_input))