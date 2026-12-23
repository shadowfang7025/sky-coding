import json
from unittest.mock import Mock, patch

import pytest

from src.external_api import transaction_converter_to_rub


def test_transaction_converter_to_rub_from_rub(transaction_rub):
    result = transaction_converter_to_rub(transaction_rub)
    assert result == 30000.00


@patch("src.external_api.requests.request")
def test_transaction_converter_to_rub_from_usd(mock_request: Mock, transaction_usd: dict):
    mock_request.return_value.status_code = 200
    mock_request.return_value.json.return_value = json.loads('{'
                                                             '"success":true,'
                                                             '"timestamp":1797931985,'
                                                             '"base":"EUR",'
                                                             '"date":"2026-12-22",'
                                                             '"rates":{"USD":1.00,"RUB":90.00}}')
    assert transaction_converter_to_rub(transaction_usd) == 720000.00
    mock_request.assert_called_once()


@patch("src.external_api.requests.request")
def test_transaction_converter_to_rub_from_eur(mock_request: Mock, transaction_eur: dict):
    mock_request.return_value.status_code = 200
    mock_request.return_value.json.return_value = json.loads('{'
                                                             '"success":true,'
                                                             '"timestamp":1797931985,'
                                                             '"base":"EUR",'
                                                             '"date":"2026-12-22",'
                                                             '"rates":{"USD":1.00,"RUB":90.00}}')
    assert transaction_converter_to_rub(transaction_eur) == 900000.00
    mock_request.assert_called_once()


def test_transaction_converter_to_rub_empty_dict():
    assert transaction_converter_to_rub({}) == "Incorrect transaction format"


def test_transaction_converter_to_rub_no_such_valute(transaction_gbp: dict):
    assert transaction_converter_to_rub(transaction_gbp) == "No transactions in such valute"


@pytest.fixture
def transaction_rub():
    return {
        "id": 441945886,
        "state": "EXECUTED",
        "date": "2019-08-26T10:50:58.294041",
        "operationAmount": {"amount": "30000.00", "currency": {"name": "руб.", "code": "RUB"}},
        "description": "Перевод организации",
        "from": "Maestro 1596837868705199",
        "to": "Счет 64686473678894779589",
    }


@pytest.fixture
def transaction_usd():
    return {
        "id": 41428829,
        "state": "EXECUTED",
        "date": "2019-07-03T18:35:29.512364",
        "operationAmount": {"amount": "8000.00", "currency": {"name": "USD", "code": "USD"}},
        "description": "Перевод организации",
        "from": "MasterCard 7158300734726758",
        "to": "Счет 35383033474447895560",
    }


@pytest.fixture
def transaction_eur():
    return {
        "id": 939719570,
        "state": "EXECUTED",
        "date": "2018-06-30T02:08:58.425572",
        "operationAmount": {"amount": "10000.00", "currency": {"name": "EUR", "code": "EUR"}},
        "description": "Перевод организации",
        "from": "Счет 75106830613657916952",
        "to": "Счет 11776614605963066702",
    }


@pytest.fixture
def transaction_gbp():
    return {
        "id": 956719570,
        "state": "EXECUTED",
        "date": "2018-06-30T02:08:58.425572",
        "operationAmount": {"amount": "10000.00", "currency": {"name": "GBP", "code": "GBP"}},
        "description": "Перевод организации",
        "from": "Счет 75106830613657916952",
        "to": "Счет 11776614605963066702",
    }
