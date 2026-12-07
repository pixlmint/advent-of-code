from aoc.day_04 import (
    calculate_cost,
    read_barcode,
)

# {{{ Samples
# {{{ Part 1
SAMPLES_PART_1: list[tuple[str, str]] = [
    (
        "rgbrgbrgbr",
        "rgb",
    ),
    (
        "?rv",
        "vr",
    ),
    ("o??v???y", "ovyvo"),
    (
        "??bg?v??",
        "bvbg",
    ),
    ("??b?????", "b"),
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


def test_read_barcode():
    assert read_barcode(SAMPLES_PART_1[1][0]) == [None, "r", "v"]


def test_calculate_cost():
    for code, expected in SAMPLES_PART_1:
        print(code)
        parsed = read_barcode(code)
        assert calculate_cost(parsed) == len(expected)


# vim: foldmethod=marker
