import pytest

from src.masks import get_mask_card_number, get_mask_account

# Блок проверки функции, маскирующей номер карты.


def test_get_mask_card_number_16_digits() -> None:
    assert get_mask_card_number("1234567890123456") == "1234 56** **** 3456"


@pytest.mark.parametrize("card_number, expected", [("12345678901234567", "12345 67** **** 4567"),
                                                   ("123456789012345678", "123456 78** **** 5678"),
                                                   ("1234567890123456789", "1234567 89** **** 6789")])
def test_get_mask_card_number_non_standard(card_number: str, expected: str) -> None:
    assert get_mask_card_number(card_number) == expected


def test_get_mask_card_number_short_number() -> None:
    with pytest.raises(ValueError) as exc_info:
        get_mask_card_number("123456789012345")

    assert str(exc_info.value) == "Invalid card number"


def test_get_mask_card_number_empty_string() -> None:
    with pytest.raises(ValueError) as exc_info:
        get_mask_card_number("")

    assert str(exc_info.value) == "Invalid card number"


def test_get_mask_card_number_wrong_type() -> None:
    with pytest.raises(ValueError):
        get_mask_card_number([])


# Блок проверки функции, маскирующей номер счёта
def test_get_mask_account_20_digits() -> None:
    assert get_mask_account("12345678901234567890") == "**7890"


@pytest.mark.parametrize("account_number, expected", [("12345678901234567890", "**7890"),
                                                      ("1234567890123456789", "**6789"),
                                                      ("123456789012345678", "**5678"),
                                                      ("12345678901234567", "**4567")])
def test_get_mask_account_non_standard(account_number: str, expected: str) -> None:
    assert get_mask_account(account_number) == expected


def test_get_mask_account_short_number() -> None:
    with pytest.raises(ValueError) as exc_info:
        get_mask_account("123")

    assert str(exc_info.value) == "Invalid bank account number"


def test_get_mask_account_empty_string() -> None:
    with pytest.raises(ValueError) as exc_info:
        get_mask_account("")

    assert str(exc_info.value) == "Invalid bank account number"


def test_get_mask_account_wrong_type() -> None:
    with pytest.raises(ValueError):
        get_mask_account("")
