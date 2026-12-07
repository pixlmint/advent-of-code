from aoc.day_05 import Button, ButtonType, Screen


def test_bksp():
    sc = Screen(12)
    sc._bksp()
    assert sc.value == 1

    sc = Screen(1)
    sc._bksp()
    assert sc.value == 0


def test_oct():
    sc = Screen(123)
    sc._oct()
    assert sc.value == 173
    sc._oct()
    assert sc.value == 255


def test_trans():
    sc = Screen(123)
    sc._trans(1, 2)
    assert sc.value == 223


def test_val():
    sc = Screen()
    sc._val(1)
    assert sc.value == 1
    sc._val(1)
    assert sc.value == 11


def test_issues():
    sc = Screen()
    sc._val(9)
    sc._val(9)
    sc._div(2)
    assert sc.value == 49

    sc = Screen()
    sc._val(9)
    sc._oct()
    sc._val(9)
    assert sc.value == 119

    sc = Screen()
    btn_val = Button(ButtonType.VAL, 9, None)
    sc.press(btn_val)
    sc.press(btn_val)
    sc.press(Button(ButtonType.DIV, 2, None))
    assert sc.value == 49


# vim: foldmethod=marker
