# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 4

raw = get_puzzle_input(YEAR, DAY)

data = raw.splitlines()
# }}}


def read_barcode(code: str) -> list[str | None]:
    return [None if s == "?" else s for s in code]


def calculate_cost(code: list[str | None] | str) -> int:
    if isinstance(code, str):
        code = read_barcode(code)

    for c in range(1, len(code) + 1):
        tmp = list(code)
        # print(tmp)
        for i, char in enumerate(code):
            # print(tmp, f"{i} % {c} = {i % c}", f"{char} ?= {tmp[i % c]}")
            if char is not None and tmp[i % c] is not None and char != tmp[i % c]:
                break
            if char is not None:
                tmp[i % c] = char

        else:
            return c

    return len(code)


def solve_part1(data):
    cost = 0
    for line in data:
        cost += calculate_cost(line)
    return cost


def solve_part2(data):
    return calculate_cost("".join(data))


if __name__ == "__main__":
    import time

    s = time.time()
    part1_answer = solve_part1(data)
    print("Part 1:", part1_answer, "Duration:", (time.time() - s) * 1e3, "ms")

    s = time.time()
    part2_answer = solve_part2(data)
    print("Part 2:", part2_answer, "Duration:", (time.time() - s) * 1e3, "ms")

# vim: foldmethod=marker
