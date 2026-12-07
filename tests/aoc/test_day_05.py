from aoc.day_05 import Button, ButtonType, Screen


def test_bksp():
    sc = Screen(12)
    assert sc._bksp() == 1

    sc = Screen(1)
    assert sc._bksp() == 0


def test_oct():
    sc = Screen(123)
    assert sc._oct() == 173
    sc.value = 173
    assert sc._oct() == 225


def test_trans():
    sc = Screen(123)
    assert sc._trans(1, 2) == 223


def test_val():
    sc = Screen()
    assert sc._val(1) == 1
    sc.value = 1
    assert sc._val(1) == 11


def test_press():
    sc = Screen()
    btn_val = Button(ButtonType.VAL, 9, None)
    sc.press(btn_val)
    sc.press(btn_val)
    sc.press(Button(ButtonType.DIV, 2, None))
    assert sc.value == 49


def test_part2():
    sc = Screen()
    val_btn = Button(ButtonType.VAL, 1, None)
    mul_btn = Button(ButtonType.MUL, 2, None)

    sc.value = 111
    sc.press(val_btn)
    assert sc.value == 1111
    sc.press(val_btn)
    assert sc.value == 1111
    sc.press(mul_btn)
    assert sc.value == 2222
    sc.press(mul_btn)
    assert sc.value == 4444
    sc.press(mul_btn)
    assert sc.value == 8888
    sc.press(mul_btn)
    assert sc.value == 8888


# vim: foldmethod=marker
