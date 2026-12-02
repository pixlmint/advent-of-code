# {{{ Setup
from elf import get_puzzle_input

YEAR = 2026
DAY = 2
USE_SAMPLE = False

sample = """rybryb""".strip()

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


def count_steps(target: str, current: str):
    for steps, tmp_current in enumerate(list(get_waypoints(current))):
        if target == tmp_current:
            return steps + 1


def solve_part1(data: list[str]):
    steps = 0
    current = "r"

    for target in data:
        steps += count_steps(target, current)
        current = target

    return steps


part1_answer = solve_part1(data)

if USE_SAMPLE:
    assert part1_answer == 16

print("Part 1:", part1_answer)


def solve_part2(data: list[str]):
    available_moves = {}

    for step in data:
        if step not in available_moves:
            available_moves[step] = 0
        available_moves[step] += 1

    total_steps = 0
    current = 'r'

    next_most_expensive_move = 'r'
    while len(available_moves) > 0:
        if next_most_expensive_move not in available_moves:
            biggest_next_move = -1
            biggest_next_move_letter = None
            for move_letter, num_moves in available_moves.items():
                this_move_price = count_steps(current, move_letter)
                if num_moves > 0 and this_move_price > biggest_next_move:
                    biggest_next_move = this_move_price
                    biggest_next_move_letter = move_letter
            if biggest_next_move_letter is None:
                raise Exception("unable to find appropriate next move")
            next_most_expensive_move = biggest_next_move_letter
            total_steps += biggest_next_move
            available_moves[next_most_expensive_move] -= 1
        total_steps += available_moves[next_most_expensive_move] * 6
        current = next_most_expensive_move
        available_moves.pop(next_most_expensive_move)

    return total_steps


part2_answer = solve_part2(data)

if USE_SAMPLE:
    assert part2_answer == 32

print("Part 2:", part2_answer)

# vim: foldmethod=marker
