
from calculator import Calculator


def test_basic_operations():
    calc = Calculator([3, 5], 100)

    assert calc.execute(["+", 0, 1, 2]) == 8
    assert calc.execute(["*", 2, 2, 3]) == 64
    assert calc.execute(["-", 3, 0, 2]) == 61

    # Register 2 was overwritten successfully
    assert calc.registers[2] == 61


def test_exact_division():
    calc = Calculator([20, 5], 100)

    assert calc.execute(["/", 0, 1, 2]) == 4


def test_target_survives_overwrite_in_history():
    calc = Calculator([3], 100)

    calc.execute(["+", 0, 0, 1])  # 6
    calc.execute(["+", 1, 1, 1])  # 12

    assert 6 in calc.generated
    assert 12 in calc.generated


def test_invalid_division():
    calc = Calculator([10, 3], 100)

    try:
        calc.execute(["/", 0, 1, 2])
        assert False, "Expected division error"
    except ValueError:
        pass


def test_positive_result():
    calc = Calculator([3, 5], 100)

    try:
        calc.execute(["-", 0, 1, 2])
        assert False, "Expected positive-value error"
    except ValueError:
        pass


if __name__ == "__main__":
    test_basic_operations()
    test_exact_division()
    test_target_survives_overwrite_in_history()
    test_invalid_division()
    test_positive_result()

    print("All tests passed!")
