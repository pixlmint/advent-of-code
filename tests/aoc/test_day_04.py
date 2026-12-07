from aoc.day_04 import fill_empty_slots, find_cheapest_sequence, read_barcode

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


def test_fill_empty_slots():
    # One slot to fill in
    code = read_barcode("?rv")
    filled = fill_empty_slots(code)
    print(filled)
    assert len(filled) == 6

    # nothing to fill in
    code = read_barcode("rgbrgbrgbr")
    filled = fill_empty_slots(code)
    print(filled)
    assert len(filled) == 1

    # 2 to fill in
    code = read_barcode("?rv?")
    filled = fill_empty_slots(code)
    print(filled)
    assert len(filled) == 12


def test_find_cheapest_sequence_easy():
    assert find_cheapest_sequence("rgb") == "rgb"


def test_find_cheapest_sequence():
    for code, expected in SAMPLES_PART_1:
        parsed = read_barcode(code)
        sequence = find_cheapest_sequence(parsed)
        assert sequence == expected


# vim: foldmethod=marker
