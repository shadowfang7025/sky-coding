import json
import os


def load_transactions_from_json(path: str) -> list[dict]:
    """Возвращает список транзакций, полученный из JSON-файла"""
    if not os.path.exists(path):
        return []
    with (open(path, "r", encoding="utf-8") as input_file):
        transactions = json.load(input_file)
        if not isinstance(transactions, list):
            return []
        if len(transactions) == 0:
            return []
        else:
            return transactions
