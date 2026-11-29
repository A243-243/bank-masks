from collections.abc import Iterator


def filter_by_currency(transactions: list, currency: str) -> Iterator[dict]:
    """Функция выбора транзакций по критерию: название валюты."""

    for transaction in transactions:
        if transaction.get("operationAmount", {}).get("currency", {}).get("code") == currency:
            yield transaction


def transaction_descriptions(transactions: list, ) -> Iterator[str]:
    """Функция выбора описания транзакций."""

    for transaction in transactions:
        yield transaction["description"]
