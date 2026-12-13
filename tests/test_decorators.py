import pytest

from src.decorators import log


# Тесты вывода в консоль
def test_log_correct_console_output(capsys) -> None:
    @log()
    def divide(num1, num2):
        return num1 / num2

    divide(10, 2)
    captured = capsys.readouterr()
    assert captured.out == "Функция divide успешно завершила работу с результатом: 5.0\n"


def test_log_error_console_output(capsys) -> None:
    @log()
    def divide(num1, num2):
        return num1 / num2

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
    captured = capsys.readouterr()
    assert captured.out == ("При вызове функции divide с переданными позиционными аргументами (10, 0) "
                            "и именованными аргументами {} произошла ошибка: ZeroDivisionError\n")


# Тесты вывода в файл
def test_log_correct_file_output(tmp_path) -> None:
    out = tmp_path / "testlog.txt"

    @log(str(out))
    def divide(num1, num2):
        return num1 / num2

    divide(10, 2)
    assert out.read_text(encoding="utf-8") == "Функция divide успешно завершила работу с результатом: 5.0\n"


def test_log_error_file_output(tmp_path) -> None:
    out = tmp_path / "testlog.txt"

    @log(str(out))
    def divide(num1, num2):
        return num1 / num2

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
    assert out.read_text(encoding="utf-8") == ("При вызове функции divide с переданными позиционными "
                                               "аргументами (10, 0) и именованными аргументами {} "
                                               "произошла ошибка: ZeroDivisionError\n")
