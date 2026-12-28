import json
import logging
import os

logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
debug_handler = logging.FileHandler("logs/utils_debug.log", "w", encoding="utf-8")
debug_handler.setLevel(logging.DEBUG)
file_formatter = logging.Formatter("%(asctime)s:%(name)s:%(levelname)s:%(message)s")
debug_handler.setFormatter(file_formatter)
logger.addHandler(debug_handler)
error_handler = logging.FileHandler("logs/utils_error.log", "w", encoding="utf-8")
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(file_formatter)
logger.addHandler(error_handler)


def load_transactions_from_json(path: str) -> list[dict]:
    """Возвращает список транзакций, полученный из JSON-файла"""
    if not os.path.exists(path):
        logger.error(f"Path {path} doesn't exists")
        return []
    with (open(path, "r", encoding="utf-8") as input_file):
        transactions = json.load(input_file)
        if not isinstance(transactions, list):
            logger.error("Incoming data isn't a list")
            return []
        if len(transactions) == 0:
            logger.error("Incoming list is empty")
            return []
        else:
            logger.info(f"Successfully extracted {len(transactions)} transactions")
            return transactions
