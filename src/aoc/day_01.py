# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 1
USE_SAMPLE = False

# }}}

# {{{ Load Input
sample = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()

raw = sample if USE_SAMPLE else get_puzzle_input(YEAR, DAY)
lines = raw.splitlines()

# {{{ Parse Input
# Adapt this to the puzzle.
data = [int(x) for x in lines]

# %% Explore
# Keep scratch variables here so they are easy to inspect and reuse.
# preview = data[:5]


# }}}
# }}}

# %% Part 1
def solve_part1(data):
    counts: dict[int, int] = {}

    for num in data:
        if num not in counts:
            counts[num] = 0
        counts[num] += 1

    sorted_counts = {}

    for key in sorted(counts, key=counts.get, reverse=True):
        sorted_counts[key] = counts[key]

    keys = list(sorted_counts.keys())

    return keys[0] * keys[1] * keys[2]

part1_answer = solve_part1(data)

if USE_SAMPLE:
    assert part1_answer == 186276

print("Part 1:", part1_answer)


# %% Part 2
def solve_part2(data):
    # Implement your solution, reusing the parsed data where helpful.
    return None


part2_answer = solve_part2(data)
print("Part 2:", part2_answer)

# vim: foldmethod=marker
