def part_2(ranges: list[str]):
    fresh_ingredients_count = 0

    # sort ranges by start of range
    sorted_ranges = sorted(ranges, key=lambda x: int(x.split("-")[0]))
    merged_ranges = []

    current_start, current_end = sorted_ranges[0].split("-")

    current_start = int(current_start)
    current_end = int(current_end)

    # merge ranges
    for item in sorted_ranges[1:]:
        range_start, range_end = item.split("-")

        range_start = int(range_start)
        range_end = int(range_end)

        if int(current_end) < int(range_start):
            merged_ranges.append([current_start, current_end])
            current_start, current_end = range_start, range_end
        else:
            current_end = max(int(current_end), int(range_end))

    merged_ranges.append([current_start, current_end])

    # count fresh ingredients
    for item in merged_ranges:
        start, end = item
        fresh_ingredients_count += end + 1 - start

    return fresh_ingredients_count
