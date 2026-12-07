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
        "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r",
        "rrovbrgogryybvro",
    )
]
# }}}
# }}}


def test_read_barcode():
    assert read_barcode(SAMPLES_PART_1[1][0]) == [None, "r", "v"]


def test_calculate_cost_part_1():
    for code, expected in SAMPLES_PART_1:
        parsed = read_barcode(code)
        assert calculate_cost(parsed) == len(expected)


def test_calculate_cost_part_2():
    for code, expected in SAMPLES_PART_2:
        parsed = read_barcode(code)
        assert calculate_cost(parsed) == len(expected)


# vim: foldmethod=marker
