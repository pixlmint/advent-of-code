from dataclasses import dataclass
from enum import Enum
from itertools import product


class ButtonType(Enum):
    OCT = 1
    BKSP = 2
    VAL = 3
    MUL = 4
    DIV = 5
    TRANS = 6


@dataclass
class Button:
    btn_type: ButtonType
    val_a: int | None
    val_b: int | None


class Screen:
    def __init__(self, value=0):
        self.value: int = value

    def _oct(self):
        self.value = int(oct(self.value)[2:])

    def _val(self, value: int):
        if self.value == 0:
            self.value = value
        else:
            self.value = int(str(f"{self.value}{value}"))

    def _mul(self, value: int):
        self.value *= value

    def _div(self, value: int):
        self.value = int(self.value / value)

    def _bksp(self):
        str_num = list(str(self.value))
        if len(str_num) > 1:
            str_num.pop()
            self.value = int("".join(str_num))
        else:
            self.value = 0

    def _trans(self, val_a: int, val_b: int):
        str_val = str(self.value)
        self.value = int(str_val.replace(str(val_a), str(val_b)))

    def press(self, btn: Button):
        if btn.btn_type == ButtonType.OCT:
            self._oct()
        if btn.btn_type == ButtonType.VAL:
            self._val(btn.val_a)  # ty: ignore[invalid-argument-type]
        if btn.btn_type == ButtonType.MUL:
            self._mul(btn.val_a)  # ty: ignore[invalid-argument-type]
        if btn.btn_type == ButtonType.DIV:
            self._div(btn.val_a)  # ty: ignore[invalid-argument-type]
        if btn.btn_type == ButtonType.BKSP:
            self._bksp()
        if btn.btn_type == ButtonType.TRANS:
            self._trans(btn.val_a, btn.val_b)  # ty: ignore[invalid-argument-type]


BUTTONS = [
    Button(ButtonType.OCT, None, None),
    Button(ButtonType.BKSP, None, None),
    Button(ButtonType.VAL, val_a=6, val_b=None),
    Button(ButtonType.MUL, val_a=9, val_b=None),
    Button(ButtonType.TRANS, 1, 9),
    Button(ButtonType.DIV, val_a=3, val_b=None),
    Button(ButtonType.MUL, val_a=7, val_b=None),
    Button(ButtonType.TRANS, 0, 9),
    Button(ButtonType.VAL, val_a=3, val_b=None),
]


SAMPLE_BUTTONS = [
    Button(ButtonType.VAL, 9, None),
    Button(ButtonType.MUL, 9, None),
    Button(ButtonType.DIV, 2, None),
    Button(ButtonType.TRANS, 1, 9),
    Button(ButtonType.OCT, None, None),
    Button(ButtonType.BKSP, None, None),
]


def solve_part1(buttons: list[Button]):
    found_numbers = []

    for r in range(1, 4):
        for combo in product(buttons, repeat=r):
            sc = Screen()
            for btn in combo:
                sc.press(btn)
            if sc.value not in found_numbers:
                found_numbers.append(sc.value)
    return sum(found_numbers)


def solve_part2():
    pass


if __name__ == "__main__":
    import time

    assert solve_part1(SAMPLE_BUTTONS) == 4268

    s = time.time()
    part1_answer = solve_part1(BUTTONS)
    print("Part 1:", part1_answer, "Duration:", (time.time() - s) * 1e3, "ms")

    s = time.time()
    part2_answer = solve_part2()
    print("Part 2:", part2_answer, "Duration:", (time.time() - s) * 1e3, "ms")

# vim: foldmethod=marker
