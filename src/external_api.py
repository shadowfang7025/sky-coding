import os

import requests
from dotenv import load_dotenv

load_dotenv('.env')

api_exchange_rates_key = os.getenv("API_EXCHANGE_RATES_KEY")
headers = {
    "apikey": f"{api_exchange_rates_key}",
}


def transaction_converter_to_rub(transaction: dict) -> float | str:
    """Выводит размер транзакции в рублях.
    Если транзакция в другой валюте, конвертирует в рубли по актуальному курсу."""
    if transaction == {}:
        return "Incorrect transaction format"
    elif transaction["operationAmount"]["currency"]["code"] == "RUB":
        transaction_amount = float(transaction["operationAmount"]["amount"])
        return transaction_amount
    elif transaction["operationAmount"]["currency"]["code"] == "USD":
        url = "https://api.apilayer.com/exchangerates_data/latest?symbols=USD,RUB&base=EUR"
        response = requests.request("GET", url, headers=headers)
        amount_in_usd = float(transaction["operationAmount"]["amount"])
        eur_to_usd_currency = float(response.json()["rates"]["USD"])
        eur_to_rub_currency = float(response.json()["rates"]["RUB"])
        amount_usd_to_rub = round(float(amount_in_usd / eur_to_usd_currency * eur_to_rub_currency), 2)
        return amount_usd_to_rub
    elif transaction["operationAmount"]["currency"]["code"] == "EUR":
        url = "https://api.apilayer.com/exchangerates_data/latest?symbols=RUB&base=EUR"
        response = requests.request("GET", url, headers=headers)
        amount_in_eur = float(transaction["operationAmount"]["amount"])
        eur_to_rub_currency = float(response.json()["rates"]["RUB"])
        amount_eur_to_rub = round(amount_in_eur * eur_to_rub_currency, 2)
        return amount_eur_to_rub
    return "No transactions in such valute"
