import pandas as pd


def load_csv_transactions(csv_path: str) -> list:
    """Считывает .csv файл и возвращает данные в виде списка словарей"""
    transactions_df = pd.read_csv(csv_path, delimiter=';', dtype_backend='numpy_nullable', encoding='utf-8-sig')
    transactions_dict = transactions_df.to_dict(orient='records')
    return list(transactions_dict)


def load_xls_transactions(xls_path: str) -> list:
    """Считывает .xlsx файл и возвращает данные в виде списка словарей"""
    transactions_df = pd.read_excel(xls_path, dtype_backend='numpy_nullable')
    transactions_dict = transactions_df.to_dict(orient='records')
    return list(transactions_dict)
