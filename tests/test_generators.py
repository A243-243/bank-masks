import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


class TestFilterByCurrency:
    """Тесты фильтрации транзакций по валюте."""

    @pytest.mark.parametrize(
        "currency, expected_ids",
        [
            ("USD", [1, 4]),
            ("EUR", [2]),
            ("RUB", [3]),
        ],
    )
    def test_filter_returns_only_requested_currency(
        self, transactions_full: list, currency: str, expected_ids: list
    ) -> None:
        # Смысл: из списка, где есть USD, EUR и RUB,
        # функция должна выдать только транзакции запрошенной валюты
        result = list(filter_by_currency(transactions_full, currency))
        assert [tx["id"] for tx in result] == expected_ids

    def test_currency_not_found(self, transactions_full: list) -> None:
        # Смысл: валюты GBP в списке нет. Генератор обязан не упасть,
        # а просто исчерпаться: первый же next() даёт StopIteration
        gen = filter_by_currency(transactions_full, "GBP")
        with pytest.raises(StopIteration):
            next(gen)

    def test_empty_list_does_not_fail(self, empty_transactions: list) -> None:
        # Смысл: на пустом списке тоже не должно быть ошибки —
        # генератор создаётся и сразу исчерпывается
        gen = filter_by_currency(empty_transactions, "USD")
        with pytest.raises(StopIteration):
            next(gen)


class TestTransactionDescriptions:
    """Тесты выдачи описаний транзакций."""

    def test_returns_descriptions_in_order(self, transactions_full: list) -> None:
        # Смысл: описания выдаются по порядку, ровно как лежат в списке
        result = list(transaction_descriptions(transactions_full))
        assert result == [
            "Перевод организации",
            "Перевод со счета на счет",
            "Перевод с карты на карту",
            "Перевод организации",
        ]

    def test_empty_list_does_not_fail(self, empty_transactions: list) -> None:
        # Смысл: пустой список — не ошибка, просто выдавать нечего
        gen = transaction_descriptions(empty_transactions)
        with pytest.raises(StopIteration):
            next(gen)

    @pytest.mark.parametrize(
        "count",
        [1, 2, 3],
    )
    def test_different_counts(self, transactions_full: list, count: int) -> None:
        # Смысл: функция работает с любым количеством транзакций —
        # берем срез фикстуры и проверяем, что выдач ровно столько же
        result = list(transaction_descriptions(transactions_full[:count]))
        assert len(result) == count


class TestCardNumberGenerator:
    """Тесты генератора номеров карт."""

    def test_range_1_to_5(self) -> None:
        # Смысл: диапазон из примера задания выдаёт пять номеров по порядку
        result = list(card_number_generator(1, 5))
        assert result == [
            "0000 0000 0000 0001",
            "0000 0000 0000 0002",
            "0000 0000 0000 0003",
            "0000 0000 0000 0004",
            "0000 0000 0000 0005",
        ]

    @pytest.mark.parametrize(
        "number, expected",
        [
            (1, "0000 0000 0000 0001"),
            (9999999999999999, "9999 9999 9999 9999"),
        ],
    )
    def test_format(self, number: int, expected: str) -> None:
        # Смысл: форматирование с нулями слева работает и на минимуме, и на максимуме.
        # (number, number) — диапазон из одного числа
        result = list(card_number_generator(number, number))
        assert result == [expected]

    def test_upper_boundary(self) -> None:
        # Смысл: на верхней границе диапазона генератор выдаёт
        # ровно 5 номеров, последний — 9999 9999 9999 9999, и не падает
        result = list(card_number_generator(9999999999999995, 9999999999999999))
        assert len(result) == 5
        assert result[-1] == "9999 9999 9999 9999"
