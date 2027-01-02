from unittest.mock import patch

import pandas as pd
import pytest

from src.loaders import load_csv_transactions, load_xls_transactions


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
