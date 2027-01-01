from unittest.mock import patch

import pandas as pd
import pytest

from src.loaders import load_csv_transactions, load_xls_transactions


@pytest.fixture
def loaders_test_data():
    return [
        {
            "id": 650703,
            "state": "EXECUTED",
            "date": "2023-09-05T11:30:32Z",
            "amount": 16210,
            "currency_name": "Sol",
            "currency_code": "PEN",
            "from": "Счет 58803664561298323391",
            "to": "Счет 39745660563456619397",
            "description": "Перевод организации",
        },
        {
            "id": 3598919,
            "state": "EXECUTED",
            "date": "2020-12-06T23:00:58Z",
            "amount": 29740,
            "currency_name": "Peso",
            "currency_code": "COP",
            "from": "Discover 3172601889670065",
            "to": "Discover 0720428384694643",
            "description": "Перевод с карты на карту",
        },
        {
            "id": 593027,
            "state": "CANCELED",
            "date": "2023-07-22T05:02:01Z",
            "amount": 30368,
            "currency_name": "Shilling",
            "currency_code": "TZS",
            "from": "Visa 1959232722494097",
            "to": "Visa 6804119550473710",
            "description": "Перевод с карты на карту",
        },
        {
            "id": 366176,
            "state": "EXECUTED",
            "date": "2020-08-02T09:35:18Z",
            "amount": 29482,
            "currency_name": "Rupiah",
            "currency_code": "IDR",
            "from": "Discover 0325955596714937",
            "to": "Visa 3820488829287420",
            "description": "Перевод с карты на карту",
        },
        {
            "id": 5380041,
            "state": "CANCELED",
            "date": "2021-02-01T11:54:58Z",
            "amount": 23789,
            "currency_name": "Peso",
            "currency_code": "UYU",
            "from": None,
            "to": "Счет 23294994494356835683",
            "description": "Открытие вклада",
        },
    ]


@patch("src.loaders.pd.read_csv")
def test_load_csv_transactions(mock_df):
    mock_df.return_value = pd.DataFrame({'id': [777, 888], 'amount': [1000, 1100]})
    assert load_csv_transactions('fake.csv') == [{'id': 777, 'amount': 1000}, {'id': 888, 'amount': 1100}]
    mock_df.assert_called_once_with('fake.csv', delimiter=';', dtype_backend='numpy_nullable', encoding='utf-8-sig')


@patch("src.loaders.pd.read_excel")
def test_load_xls_transactions(mock_df):
    mock_df.return_value = pd.DataFrame({'id': [777, 888], 'amount': [1000, 1100]})
    assert load_xls_transactions('fake.xslx')[:5] == [{'id': 777, 'amount': 1000}, {'id': 888, 'amount': 1100}]
    mock_df.assert_called_once_with('fake.xslx', dtype_backend='numpy_nullable')
