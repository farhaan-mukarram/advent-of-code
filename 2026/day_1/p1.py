import operator
from collections import Counter
from functools import reduce


def part_1(ids_list) -> int:
    counter = Counter(ids_list)
    most_common = [int(x[0]) for x in counter.most_common(3)]

    prod = reduce(operator.mul, most_common)

    return prod
