import json

import pytest

from src.utils import load_transactions_from_json


@pytest.fixture
def invalid_transactions():
    return {
        "this": "is",
        "a": "dict_file"
    }


def test_load_transactions_from_json_not_list(tmp_path, invalid_transactions) -> None:
    path_to_file = tmp_path / "transactions.json"
    with path_to_file.open("w", encoding="utf-8") as file:
        json.dump(invalid_transactions, file, ensure_ascii=False, indent=4)
        assert load_transactions_from_json("transactions.json") == []


def test_load_transactions_from_json_empty_file(tmp_path) -> None:
    path_to_file = tmp_path / "transactions.json"
    path_to_file.touch()
    assert load_transactions_from_json("transactions.json") == []


def test_load_transactions_from_json_no_such_path(tmp_path) -> None:
    path_to_file = tmp_path / "transactions.json"
    path_to_file.touch()
    assert load_transactions_from_json("wrong_filename.json") == []
