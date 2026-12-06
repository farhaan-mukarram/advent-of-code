from utils import parse_input
from p1 import part_1

if __name__ == "__main__":
    puzzle_input = parse_input("input.txt")
    p1_solution = part_1(puzzle_input)

    print(f"The solution (part 1) is {p1_solution}")
