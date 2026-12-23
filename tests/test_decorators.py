import pytest

from src.decorators import log


# Тесты вывода в консоль
def test_log_correct_console_output(capsys) -> None:
    @log()
    def divide(num1, num2):
        return num1 / num2

    divide(10, 2)
    captured = capsys.readouterr()
    assert captured.out == "divide ok: 5.0\n"


def test_log_error_console_output(capsys) -> None:
    @log()
    def divide(num1, num2):
        return num1 / num2

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
    captured = capsys.readouterr()
    assert captured.out == "divide error: ZeroDivisionError. Inputs: (10, 0), {}\n"


# Тесты вывода в файл
def test_log_correct_file_output(tmp_path) -> None:
    out = tmp_path / "testlog.txt"

    @log(str(out))
    def divide(num1, num2):
        return num1 / num2

    divide(10, 2)
    assert out.read_text(encoding="utf-8") == "divide ok: 5.0\n"


def test_log_error_file_output(tmp_path) -> None:
    out = tmp_path / "testlog.txt"

    @log(str(out))
    def divide(num1, num2):
        return num1 / num2

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
    assert out.read_text(encoding="utf-8") == "divide error: ZeroDivisionError. Inputs: (10, 0), {}\n"
