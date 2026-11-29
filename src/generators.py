from collections.abc import Iterator


def filter_by_currency(transactions: list, currency: str) -> Iterator[dict]:
    """Функция выбора транзакций по критерию: название валюты."""

    for transaction in transactions:
        if transaction.get("operationAmount", {}).get("currency", {}).get("code") == currency:
            yield transaction


def transaction_descriptions(
    transactions: list,
) -> Iterator[str]:
    """Функция выбора описания транзакций."""

    for transaction in transactions:
        yield transaction["description"]


def card_number_generator(start: int, end: int) -> Iterator[str]:
    """Функция генерации номера банковкой карты в формате 0000 0000 0000 0001."""

    for number in range(start, end + 1):
        digits = f"{number:016d}"
        yield f"{digits[:4]} {digits[4:8]} {digits[8:12]} {digits[12:16]}"
