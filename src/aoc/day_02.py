# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 2
USE_SAMPLE = True

sample = """obbvb""".strip()

raw = sample if USE_SAMPLE else get_puzzle_input(YEAR, DAY)
lines = raw.splitlines()

data = [int(x) for x in lines]
# }}}


# %% Part 1
def solve_part1(data):
    pass

part1_answer = solve_part1(data)

if USE_SAMPLE:
    assert part1_answer == 16

print("Part 1:", part1_answer)


# %% Part 2
def solve_part2(data):
    pass


part2_answer = solve_part2(data)

if USE_SAMPLE:
    assert part2_answer == 193050

print("Part 2:", part2_answer)

# vim: foldmethod=marker
