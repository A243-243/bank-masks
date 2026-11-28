def filter_by_currency(transactions: list, currency: str):
    """Функция выбора транзакций по критерию: название валюты."""


    for transaction in transactions:
        if transaction.get("operationAmount", {}).get("currency", {}).get("code") == currency:
            yield transaction
