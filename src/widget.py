from datetime import datetime, date

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(incoming_data: str) -> str | None:
    """Функция маскирует номер счёта или номер карты из поступающих строк"""
    data_numerical_part = "".join(s for s in incoming_data if s.isdigit())
    if not isinstance(incoming_data, str):
        raise TypeError("Only string is accepted")
    if len(data_numerical_part) < 4 or incoming_data == "" or len(data_numerical_part) > 20:
        return "Invalid input"
    elif len(data_numerical_part) == 16:
        return get_mask_card_number(incoming_data)
    elif len(data_numerical_part) == 20:
        return get_mask_account(incoming_data)
    else:
        return "Incorrect card number or bank account number"


def get_date(date_and_time: str) -> str:
    """Функция преобразует формат даты из ISO-строки в ДД.ММ.ГГГГ"""
    if not isinstance(date_and_time, str):
        raise TypeError("Only string is accepted")
    value = date_and_time.strip()
    if not value:
        raise ValueError("Date string is empty")
    format_template = "%d.%m.%Y"
    try:
        date_raw_formatted = datetime.fromisoformat(date_and_time)
    except ValueError as exc_info:
        raise ValueError(f"Invalid ISO date") from exc_info
    date_formatted = date_raw_formatted.strftime(format_template)
    return date_formatted
