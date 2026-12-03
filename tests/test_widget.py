import pytest

from src.widget import get_date, mask_account_card


# Тесты функции маскировки номера карты или банковского счёта
@pytest.mark.parametrize(
    "incoming_string, expected",
    [
        ("Visa Platinum 1234567890123456", "Visa Platinum 1234 56** **** 3456"),
        ("Счёт 12345678901234567890", "Счёт **7890"),
        ("Счёт 123456789012345678901", "Invalid input"),
        ("Счёт 123", "Invalid input"),
        ("Visa", "Invalid input"),
        ("", "Invalid input"),
        ("Visa Classic 123456789012345", "Incorrect card number or bank account number"),
        ("Счёт 1234567890123456789", "Incorrect card number or bank account number"),
    ])
def test_mask_account_card(incoming_string: str, expected: str) -> None:
    assert mask_account_card(incoming_string) == expected


def test_mask_account_card_wrong_type() -> None:
    with pytest.raises(TypeError):
        mask_account_card([])


# Тесты функции, форматирующей дату
@pytest.mark.parametrize("date_raw, formatted_date", [("2026-12-02T22:03", "02.12.2026"),
                                                      ("2026-12-02T22:03:15", "02.12.2026"),
                                                      ("20261202T220315+0300", "02.12.2026"),
                                                      ("2026-W49-3T22:03:15+03:00", "02.12.2026"),
                                                      ("20261202T220315Z", "02.12.2026"),
                                                      ("2026W493T220315+0300", "02.12.2026"),
                                                      ])
def test_get_date(date_raw: str, formatted_date: str) -> None:
    assert get_date(date_raw) == formatted_date


@pytest.fixture()
def incorrect_date() -> str:
    return "123456"


def test_get_date_if_date_incorrect(incorrect_date: str) -> None:
    with pytest.raises(ValueError) as exc_info:
        get_date(incorrect_date)

    assert str(exc_info.value) == "Invalid ISO date"


def test_get_date_empty_string() -> None:
    with pytest.raises(ValueError) as exc_info:
        get_date("")

    assert str(exc_info.value) == "Date string is empty"


def test_get_date_wrong_type() -> None:
    with pytest.raises(TypeError) as exc_info:
        get_date({})

    assert str(exc_info.value) == "Only string is accepted"
