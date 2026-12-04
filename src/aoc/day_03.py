# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 3

data = get_puzzle_input(YEAR, DAY)
# }}}

# Part 1 Duration: 22.0487117767334 ms
# Part 2 Duration: 1189.2576217651367 ms

import math
from dataclasses import dataclass

import numpy as np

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


def read_tree_map(map: str) -> np.ndarray:
    lines = [list(l) for l in map.strip().splitlines()]

    grid = np.zeros((len(lines), len(lines[0])), dtype=np.int32)

    for x, line in enumerate(lines):
        for y, cell in enumerate(line):
            if cell == TREE_CHAR:
                grid[x][y] = 1
    return grid


def are_points_on_line(a: Point, b: Point) -> bool:
    return a.x == b.x or a.y == b.y


def calculate_distance(a: Point, b: Point) -> float:
    return math.sqrt(pow(a.x - b.x, 2) + pow(a.y - b.y, 2))


def calculate_perpendicular_point(A: Point, B: Point, *, clockwise=True) -> Point:
    dx = B.x - A.x
    dy = B.y - A.y

    if clockwise:
        return Point(A.x - dy, A.y + dx)
    else:
        return Point(A.x + dy, A.y - dx)


def find_top_right_corner_candidates(
    top_left: Point, grid: np.ndarray, *, with_rotation=False
) -> list[Point]:
    candidates: list[Point] = []
    if not with_rotation:
        search_grid = grid[top_left.y : top_left.y + 1, top_left.x + 1 :]
    else:
        search_grid = grid[top_left.y :, top_left.x + 1 :]

    for y, row in enumerate(search_grid):
        for x, cell in enumerate(row):
            if cell == 0:
                continue

            candidates.append(Point(top_left.x + x + 1, top_left.y + y))

    return candidates


def detect_squares(
    grid: np.ndarray, *, with_rotation=False
) -> list[tuple[Point, Point, Point, Point]]:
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

    def has_tree_at(p: Point, grid: np.ndarray) -> bool:
        if p.x > grid.shape[1] - 1 or p.y > grid.shape[0] - 1:
            return False
        if p.x < 0 or p.y < 0:
            return False
        return grid[p.y][p.x] == 1

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == 0:
                continue
            candidates = find_top_right_corner_candidates(
                Point(x, y), grid, with_rotation=with_rotation
            )

            if len(candidates) > 0:
                for candidate in candidates:
                    bl = calculate_perpendicular_point(Point(x, y), candidate)
                    br = calculate_perpendicular_point(
                        candidate, Point(x, y), clockwise=False
                    )
                    if has_tree_at(bl, grid) and has_tree_at(br, grid):
                        squares.append((Point(x, y), candidate, bl, br))

    return squares


def solve_part1(data):
    grid = read_tree_map(data)
    squares = detect_squares(grid)

    return len(squares)


def solve_part2(data):
    grid = read_tree_map(data)
    squares = detect_squares(grid, with_rotation=True)

    return len(squares)


if __name__ == "__main__":
    import time

    s = time.time()
    part1_answer = solve_part1(data)
    print("Part 1:", part1_answer, "Duration:", (time.time() - s) * 1e3, "ms")

    s = time.time()
    part2_answer = solve_part2(data)
    print("Part 2:", part2_answer, "Duration:", (time.time() - s) * 1e3, "ms")

# vim: foldmethod=marker
