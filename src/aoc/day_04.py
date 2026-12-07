# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 4

raw = get_puzzle_input(YEAR, DAY)

data = raw.splitlines()
# }}}


LETTERS = list("roygbv")


def read_barcode(code: str) -> list[str | None]:
    return [None if s == "?" else s for s in code]


def fill_empty_slots(code: list[str | None]) -> list[list[str]]:
    if len(code) == len([x for x in code if x is not None]):
        return [code]  # ty: ignore[invalid-explicit-return]

    candidate_matrix = {}

    for i, letter in enumerate(code):
        if letter is None:
            candidate_matrix[i] = LETTERS
        else:
            candidate_matrix[i] = list(letter * len(LETTERS))

    return [list(col) for col in zip(*candidate_matrix.values())]


def find_cheapest_sequence(code: list[str | None] | str) -> str:
    if isinstance(code, str):
        code = read_barcode(code)
    sequence = ""
    for letter in code:
        if letter is not None:
            sequence += letter
    return sequence


def solve_part1(data):
    pass


def solve_part2(data):
    pass


if __name__ == "__main__":
    import time

    s = time.time()
    part1_answer = solve_part1(data)
    print("Part 1:", part1_answer, "Duration:", (time.time() - s) * 1e3, "ms")

    s = time.time()
    part2_answer = solve_part2(data)
    print("Part 2:", part2_answer, "Duration:", (time.time() - s) * 1e3, "ms")

# vim: foldmethod=marker
