# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 2
USE_SAMPLE = False

sample = """obbvb""".strip()

raw = sample if USE_SAMPLE else get_puzzle_input(YEAR, DAY)
lines = raw.splitlines()

data = list(lines[0])
# }}}


def get_waypoints(curr):
    if curr == "r":
        return "oygbvr"
    if curr == "o":
        return "ygbvro"
    if curr == "y":
        return "gbvroy"
    if curr == "g":
        return "bvroyg"
    if curr == "b":
        return "vroygb"
    if curr == "v":
        return "roygbv"


def solve_part1(data: list[str]):
    steps = 0
    current = "r"

    for target in data:
        for tmp_current in list(get_waypoints(current)):
            steps += 1
            if target == tmp_current:
                current = target
                break

    return steps


part1_answer = solve_part1(data)

if USE_SAMPLE:
    assert part1_answer == 16

print("Part 1:", part1_answer)


def solve_part2(data):
    pass


part2_answer = solve_part2(data)

if USE_SAMPLE:
    assert part2_answer == 193050

print("Part 2:", part2_answer)

# vim: foldmethod=marker
