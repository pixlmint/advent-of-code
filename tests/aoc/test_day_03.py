from aoc.day_03 import (
    Point,
    TreeMap,
    are_points_on_line,
    calculate_distance,
    detect_squares,
    read_tree_map,
)

SAMPLES: list[tuple[str, int]] = [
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


def test_read_tree_map_basic():
    map, _ = SAMPLES[0]

    grid = read_tree_map(map)

    assert isinstance(grid, TreeMap)
    assert len(grid.trees) == 4


def test_read_tree_map_points():
    map, _ = SAMPLES[1]
    grid = read_tree_map(map)

    assert len(grid.trees) == 4
    assert grid.trees[0].x == 0 and grid.trees[0].y == 1
    assert grid.trees[1].x == 0 and grid.trees[1].y == 4
    assert grid.trees[2].x == 3 and grid.trees[2].y == 1
    assert grid.trees[3].x == 3 and grid.trees[3].y == 4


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


def test_detect_squares():
    for sample_index, (map, num_squares) in enumerate(SAMPLES):
        squares = detect_squares(read_tree_map(map))
        print(sample_index)
        print_squares(squares)
        assert len(squares) == num_squares
