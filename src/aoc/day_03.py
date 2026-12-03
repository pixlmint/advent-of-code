# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 3
USE_SAMPLE = False

sample = """
#...#
.....
.....
.....
#...#
""".strip()

raw = sample if USE_SAMPLE else get_puzzle_input(YEAR, DAY)

data = raw
# }}}

import math
from dataclasses import dataclass

TREE_CHAR = "#"


@dataclass
class Point:
    x: int
    y: int


@dataclass
class TreeMap:
    trees: list[Point]

    def has_tree_at(self, p: Point) -> bool:
        for point in self.trees:
            if p.x == point.x and p.y == point.y:
                return True
        return False


def read_tree_map(map: str) -> TreeMap:
    lines = [list(l) for l in map.strip().splitlines()]

    grid = TreeMap([])

    for x, line in enumerate(lines):
        for y, cell in enumerate(line):
            if cell == TREE_CHAR:
                grid.trees.append(Point(x, y))
    return grid


def are_points_on_line(a: Point, b: Point) -> bool:
    return a.x == b.x or a.y == b.y


def calculate_distance(a: Point, b: Point) -> float:
    return math.sqrt(pow(a.x - b.x, 2) + pow(a.y - b.y, 2))


def detect_squares(grid: TreeMap) -> list[tuple[Point, Point, Point, Point]]:
    squares = []
    checked_combinations: list[str] = []

    def index_key(a: int, b: int):
        if a > b:
            return f"{a}_{b}"
        else:
            return f"{b}_{a}"

    def already_checked(a: int, b: int):
        return index_key(a, b) in checked_combinations

    def mark_checked(a: int, b: int):
        checked_combinations.append(index_key(a, b))

    for i, point in enumerate(grid.trees):
        for j, other_point in enumerate(grid.trees):
            if i == j or already_checked(i, j) or point.x != other_point.x:
                continue
            distance = calculate_distance(point, other_point)

            bl = Point(int(point.x + distance), point.y)
            br = Point(int(other_point.x + distance), other_point.y)
            if grid.has_tree_at(bl) and grid.has_tree_at(br):
                squares.append((point, other_point, bl, br))
            mark_checked(i, j)

    return squares


def solve_part1(data):
    grid = read_tree_map(data)
    print(grid)
    squares = detect_squares(grid)

    return len(squares)


def solve_part2(data: list[str]):
    pass


if __name__ == "__main__":
    part1_answer = solve_part1(data)

    if USE_SAMPLE:
        assert part1_answer == 16

    print("Part 1:", part1_answer)

    part2_answer = solve_part2(data)

    if USE_SAMPLE:
        assert part2_answer == 32

    print("Part 2:", part2_answer)

# vim: foldmethod=marker
