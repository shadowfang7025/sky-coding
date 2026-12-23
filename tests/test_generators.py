import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


# Тесты функции, фильтрующей транзакции по типу валюты
def test_filter_by_currency_usd(transactions_for_tests: list[dict], filtered_usd_transactions: str) -> None:
    usd_transactions = filter_by_currency(transactions_for_tests, "USD")
    for i in range(2):
        assert next(usd_transactions) == filtered_usd_transactions[i]


def test_filter_by_currency_rub(transactions_for_tests: list[dict], filtered_rub_transactions: str) -> None:
    rub_transactions = filter_by_currency(transactions_for_tests, "RUB")
    for i in range(2):
        assert next(rub_transactions) == filtered_rub_transactions[i]


def test_filter_by_currency_eur(transactions_for_tests: list[dict]) -> None:
    eur_transactions = filter_by_currency(transactions_for_tests, "EUR")
    with pytest.raises(ValueError) as e:
        next(eur_transactions)
    assert str(e.value) == "No transactions found"


def test_filter_by_currency_empty_list() -> None:
    usd_transactions = filter_by_currency([], "USD")
    with pytest.raises(ValueError) as e:
        next(usd_transactions)
    assert str(e.value) == "No transactions found"


# Тесты функции, выводящей тексты описаний транзакций
def test_transaction_descriptions(transactions_for_tests: list[dict], description_texts: list[str]) -> None:
    descriptions = transaction_descriptions(transactions_for_tests)
    for i in range(5):
        assert (next(descriptions)) == description_texts[i]


def test_transaction_descriptions_insufficient_transactions(
    transactions_for_tests: list[dict], description_texts: list[str]
) -> None:
    descriptions = transaction_descriptions(transactions_for_tests)
    for i in range(5):
        assert (next(descriptions)) == description_texts[i]
    with pytest.raises(IndexError) as e:
        next(descriptions)
    assert str(e.value) == "No more descriptions found"


def test_transaction_descriptions_empty_list() -> None:
    descriptions = transaction_descriptions([])
    with pytest.raises(ValueError) as e:
        next(descriptions)
    assert str(e.value) == "No descriptions found"


# Тесты функции-генератора номеров банковских карт
def test_card_number_generator_first_five(card_nums_1_to_5: list[str]) -> None:
    for card_number in card_number_generator(1, 5):
        assert card_number in card_nums_1_to_5


def test_card_number_generator_last_five(card_nums_last_5: list[str]) -> None:
    for card_number in card_number_generator(9999999999999995, 9999999999999999):
        assert card_number in card_nums_last_5
