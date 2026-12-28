import logging

logger = logging.getLogger('masks')
logger.setLevel(logging.DEBUG)
debug_handler = logging.FileHandler("logs/masks_debug.log", "w", encoding="utf-8")
file_formatter = logging.Formatter("%(asctime)s:%(name)s:%(levelname)s:%(message)s")
debug_handler.setFormatter(file_formatter)
logger.addHandler(debug_handler)
error_handler = logging.FileHandler("logs/masks_error.log", "w", encoding="utf-8")
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(file_formatter)
logger.addHandler(error_handler)


def get_mask_card_number(card_number: str) -> str:
    """Функция маскирует номер банковской карты из 16 цифр"""
    if len(card_number) < 16:
        logger.error("Invalid card number income")
        raise ValueError("Invalid card number")
    card_number_masked = f"{card_number[:-12]} {card_number[-12:-10]}** **** {card_number[-4:]}"
    logger.info(f"Card number correctly masked: {card_number_masked}")
    return card_number_masked


def get_mask_account(bank_account_number: str) -> str:
    """Функция маскирует номер счёта из >= 4 цифр"""
    if len(bank_account_number) < 4:
        logger.error("Invalid bank_account_number income")
        raise ValueError("Invalid bank account number")
    bank_account_number_masked = f"{bank_account_number[:-20]}**{bank_account_number[-4:]}"
    logger.info(f"Bank account correctly masked: {bank_account_number_masked}")
    return bank_account_number_masked
