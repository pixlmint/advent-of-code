import numpy as np

from aoc.day_03 import (
    Point,
    TreeMap,
    are_points_on_line,
    calculate_distance,
    calculate_perpendicular_point,
    detect_squares,
    find_top_right_corner_candidates,
    read_tree_map,
)

# {{{ Samples
# {{{ Part 1
SAMPLES_PART_1: list[tuple[str, int]] = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#..#
.....
.....
.#..#
.....
""",
        1,
    ),
    (
        """
.....
.....
.##..
.##..
.....
""",
        1,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        1,
    ),
    (
        """
#..#
.##.
.##.
#..#
""",
        2,
    ),
    (
        """
#...#
.....
..#.#
.....
#.#.#
""",
        2,
    ),
    (
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
        2,
    ),
    (
        """
.##..
.##.#
.....
#.##.
..##.
""",
        2,
    ),
    (
        """
#.#.#
.....
#.#.#
.....
#.#.#
""",
        5,
    ),
    (
        """
#####
#####
#####
#####
#####
""",
        30,
    ),
]
# }}}

# {{{ Part 2
SAMPLES_PART_2 = [
    (
        """
#...#
.....
.....
.....
#...#
""",
        1,
    ),
    (
        """
.#...
....#
.....
#....
...#.
""",
        1,
    ),
    (
        """
..#..
.....
#...#
.....
..#..
""",
        1,
    ),
    (
        """
....#..
.......
#......
.......
......#
.......
..#....
""",
        1,
    ),
    (
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
        6,
    ),
    (
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
        6,
    ),
    (
        """
#.###
.##.#
##.##
.#.#.
.##.#
""",
        5,
    ),
    (
        """
#######
#######
#######
#######
#######
#######
#######
""",
        196,
    ),
]
# }}}
# }}}


def test_read_tree_map_basic():
    map, _ = SAMPLES_PART_1[0]

    grid = read_tree_map(map)

    assert isinstance(grid, np.ndarray)
    assert grid[0][0] == 1
    assert grid[0][1] == 0
    assert grid.sum() == 4


def test_are_points_on_line():
    assert are_points_on_line(Point(0, 0), Point(0, 1))
    assert not are_points_on_line(Point(0, 0), Point(1, 1))


def test_calculate_distance():
    assert calculate_distance(Point(0, 0), Point(0, 1)) == 1
    assert round(calculate_distance(Point(0, 0), Point(2, 2)), 1) == 2.8
    assert calculate_distance(Point(0, 0), Point(0, 4)) == 4


def test_has_tree_at():
    grid = TreeMap([Point(0, 0)])

    assert grid.has_tree_at(Point(0, 0))
    assert not grid.has_tree_at(Point(0, 1))
    assert not grid.has_tree_at(Point(1, 1))
    assert not grid.has_tree_at(Point(-1, 1))


def test_find_top_right_corner_candidates():
    grid = read_tree_map(SAMPLES_PART_1[0][0])

    candidates = find_top_right_corner_candidates(
        Point(0, 0), grid, with_rotation=False
    )

    assert len(candidates) == 1
    assert candidates[0] == Point(4, 0)


def test_find_top_right_corner_candidates_with_rotation_basic():
    grid = read_tree_map(SAMPLES_PART_1[0][0])

    candidates = find_top_right_corner_candidates(Point(0, 0), grid, with_rotation=True)

    assert len(candidates) == 2
    assert candidates[0] == Point(4, 0)
    assert candidates[1] == Point(4, 4)


def test_find_top_right_corner_candidates_part1_sample2():
    sample = """
.#..#
.....
.....
.#..#
.....
    """
    grid = read_tree_map(sample)
    c = find_top_right_corner_candidates(Point(1, 0), grid)
    assert len(c) == 1
    assert c[0] == Point(4, 0)


def test_calculate_perpendicular_point():
    # Basic, along x axis, find point on y axis
    assert calculate_perpendicular_point(Point(0, 0), Point(1, 0)) == Point(0, 1)
    assert calculate_perpendicular_point(Point(0, 0), Point(2, 0)) == Point(0, 2)

    # Anticlockwise
    assert calculate_perpendicular_point(
        Point(2, 0), Point(0, 0), clockwise=False
    ) == Point(2, 2)

    # Advanced, with rotation
    assert calculate_perpendicular_point(Point(1, 0), Point(4, 1)) == Point(0, 3)

    # Failing (Part 1 Sample 2)
    assert calculate_perpendicular_point(Point(1, 0), Point(4, 0)) == Point(1, 3)


def print_squares(squares: list[tuple[Point, Point, Point, Point]]):
    grid: list[list[str]] = []
    col_count = 0
    for square in squares:
        for point in square:
            col_count = max(col_count, point.y)
    col_count += 1

    for i, square in enumerate(squares):
        for point in square:
            while len(grid) - 1 < point.x:
                grid.append(list("." * col_count))
            grid[point.x][point.y] = f"{i}"

    for line in grid:
        print("".join(line))


def test_detect_squares_part1():
    for sample_index, (map, num_squares) in enumerate(SAMPLES_PART_1):
        grid = read_tree_map(map)
        squares = detect_squares(grid, with_rotation=False)
        print(sample_index)
        print_squares(squares)
        assert len(squares) == num_squares


def test_detect_squares_part2():
    for sample_index, (map, num_squares) in enumerate(SAMPLES_PART_2):
        grid = read_tree_map(map)
        squares = detect_squares(grid, with_rotation=True)
        print(sample_index)
        print_squares(squares)
        assert len(squares) == num_squares


# vim: foldmethod=marker
