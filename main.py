"""Модуль main.py — точка входа в приложение.

Предназначен для запуска и демонстрации работы функций маскирования
банковских данных из модуля src.masks:
- get_mask_card_number — маскирует номер карты по шаблону XXXX XX** **** XXXX;
- get_mask_account — маскирует номер счета по шаблону **XXXX.

В текущем виде содержит тестовые примеры с фиксированными данными.
В будущем может быть расширен для обработки пользовательского ввода.
"""

from src.masks import get_mask_account, get_mask_card_number
from src.widget import get_date, get_user_input, mask_account_card
from src.generators import filter_by_currency
from src.generators import transaction_descriptions
from src.generators import card_number_generator
from src.decorators import  log

def main()-> None:
    """Запускает демонстрацию работы функций маскирования банковских данных.

    Выполняет тестирование:
    - маскирует номер карты через get_mask_card_number;
    - маскирует номер счета через get_mask_account.

    Выводит результаты в консоль в формате: «Исходное значение → Результат».
    """
    # Тестирование маскирования карты
    card_number = "7000792289606361"
    masked_card = get_mask_card_number(card_number)
    print(f"Карта: {card_number} → {masked_card}")

    # Тестирование маскирования счета
    account_number = "73654108430135874305"
    masked_account = get_mask_account(account_number)
    print(f"Счет: {account_number} → {masked_account}")

    # Тестирование определения типа счет/карта
    account_or_card_number = "MasterCard 7158300734726758"
    of_card_or_account_type = mask_account_card(account_or_card_number)
    print(f"Тип: {account_or_card_number} → {of_card_or_account_type}")

    # Тестирование перевода даты в формат ВВ.ММ.ГГГГ
    date_ISO = "2024-03-11T02:26:18.671407"
    formatted_date = get_date(date_ISO)
    print(f"Дата: {date_ISO} → {formatted_date}")

    # user_data = get_user_input()
    # print(f"Результат: {mask_account_card(user_data)}")
    # print(f"Дата: {get_date('2024-03-11T02:26:18.671407')}")

    # Тестирование фильтрации валюты
    transactions = (
        [
            {
                "id": 939719570,
                "state": "EXECUTED",
                "date": "2018-06-30T02:08:58.425572",
                "operationAmount": {
                    "amount": "9824.07",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод организации",
                "from": "Счет 75106830613657916952",
                "to": "Счет 11776614605963066702"
            },
            {
                "id": 142264268,
                "state": "EXECUTED",
                "date": "2019-04-04T23:20:05.206878",
                "operationAmount": {
                    "amount": "79114.93",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод со счета на счет",
                "from": "Счет 19708645243227258542",
                "to": "Счет 75651667383060284188"
            },
            {
                "id": 873106923,
                "state": "EXECUTED",
                "date": "2019-03-23T01:09:46.296404",
                "operationAmount": {
                    "amount": "43318.34",
                    "currency": {
                        "name": "руб.",
                        "code": "RUB"
                    }
                },
                "description": "Перевод со счета на счет",
                "from": "Счет 44812258784861134719",
                "to": "Счет 74489636417521191160"
            },
            {
                "id": 895315941,
                "state": "EXECUTED",
                "date": "2018-08-19T04:27:37.904916",
                "operationAmount": {
                    "amount": "56883.54",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод с карты на карту",
                "from": "Visa Classic 6831982476737658",
                "to": "Visa Platinum 8990922113665229"
            },
            {
                "id": 594226727,
                "state": "CANCELED",
                "date": "2018-09-12T21:27:25.241689",
                "operationAmount": {
                    "amount": "67314.70",
                    "currency": {
                        "name": "руб.",
                        "code": "RUB"
                    }
                },
                "description": "Перевод организации",
                "from": "Visa Platinum 1246377376343588",
                "to": "Счет 14211924144426031657"
            }
        ]
    )

    # Тестирование выбора транзакций по критерию названия валюты
    usd_transactions = filter_by_currency(transactions, "USD")
    print(next(usd_transactions))
    print(next(usd_transactions))
    print(next(usd_transactions))
    # print(next(usd_transactions))# <- здесь будет ошибка. Это ожидаемо!

    # Тестирование функции выбора описания транзакций
    descriptions = transaction_descriptions(transactions)
    for _ in range(5):
        print(next(descriptions))

    # Тестирование функции генерации номера банковкой карты в формате 0000 0000 0000 0001
    for card_number in card_number_generator(1, 5):
        print(card_number)


@log(filename="mylog.txt")
def my_function(x, y):
    return x + y


my_function(1, 2)          # успешный вызов: в mylog.txt появится "my_function ok"


@log(filename="mylog.txt")
def my_function_error(x, y):
    return x + y


my_function_error(1, "2")  # ошибочный вызов: добавится "my_function_error error: TypeError. Inputs: (1, '2'), {}"

if __name__ == "__main__":
    main()
