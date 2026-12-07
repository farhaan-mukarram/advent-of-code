from collections import Counter

COLOR_TO_INDEX_DICT = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
INDEX_TO_COLOR_DICT = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}


def find_max(d: dict[str, int]) -> tuple[str, int]:
    max_cost = -1
    max_color = ""

    for color, cost in d.items():
        if cost > max_cost:
            max_cost = cost
            max_color = color

    return max_color, max_cost


def part_2(program) -> int:
    curr_color = "r"
    total_distance = 0

    waypoint_counter = dict(Counter(program))

    while len(waypoint_counter.keys()) > 0:
        COLOR_TO_COST_DICT = {k: 0 for k in COLOR_TO_INDEX_DICT}

        curr_index = COLOR_TO_INDEX_DICT[curr_color]
        for color, idx in COLOR_TO_INDEX_DICT.items():
            # Ensure color can be used
            if color not in waypoint_counter:
                continue

            next_index = idx

            if next_index <= curr_index:
                next_index += 6

            cost = next_index - curr_index

            # Add cost for color
            COLOR_TO_COST_DICT[color] = cost

        color_to_pick, max_cost = find_max(COLOR_TO_COST_DICT)
        waypoint_counter[color_to_pick] = waypoint_counter.get(color_to_pick, 0) - 1
        total_distance += max_cost
        # print(
        #     f"curr color = {curr_color}, color to pick = {color_to_pick}, cost (max) = {max_cost}"
        # )
        # print(waypoint_counter)

        # delete color if no more remaining
        if waypoint_counter[color_to_pick] == 0:
            del waypoint_counter[color_to_pick]

        curr_color = color_to_pick

    print(total_distance)
    return total_distance
