COLOR_TO_INDEX_DICT = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def part_1(program) -> int:
    curr_color = "r"
    total_distance = 0

    for next_color in program:
        curr_index = COLOR_TO_INDEX_DICT[curr_color]
        next_index = COLOR_TO_INDEX_DICT[next_color]

        if next_index <= curr_index:
            next_index += 6

        distance = next_index - curr_index
        # print(f"distance = {distance}, prev = {curr_color}, next = {next_color}")
        total_distance += distance
        curr_color = next_color

    return total_distance
