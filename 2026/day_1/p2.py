import operator
from collections import Counter
from functools import reduce

n = 3


def part_2(ids_list) -> int:
    counter = Counter(ids_list)

    least_common = [int(x[0]) for x in counter.most_common()[: -n - 1 : -1]]

    prod = reduce(operator.mul, least_common)

    return prod
