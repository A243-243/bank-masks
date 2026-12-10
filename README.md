# Widget банковских операций клиента

Проект для обработки данных о банковских операциях клиента: маскировка реквизитов карт и счетов,
форматирование дат, фильтрация и генерация тестовых данных.

## Цель проекта

Реализация набора утилит для безопасной работы с банковскими данными:
*   Маскирование номеров карт и счетов (оставление только последних 4 цифр).
*   Определение типа данных (карта или счет) и автоматическое применение маски.
*   Конвертация даты из ISO-формата в читаемый вид (ДД.ММ.ГГГГ).
*   Фильтрация транзакций по валюте и статусу.
*   Сортировка операций по дате.
*   Генерация тестовых данных (номера карт, описания транзакций).

## Установка

1. Клонируйте репозиторий:
   git clone https://github.com/A243-243/bank-masks.git
2. Установите зависимости (проект использует Poetry):
   poetry install

## Использование

Основные функции маскирования и работы с датами (src/masks.py, src/widget.py)
*   get_mask_card_number(card_number) — маскирует номер карты, оставляя видимыми только последние 4 цифры.
*   get_mask_account(account_number) — маскирует номер счета, оставляя видимыми только последние 4 цифры.
*   mask_account_card(data) — автоматически определяет тип данных (карта или счет) и применяет соответствующую маску.
*   get_date(iso_date) — конвертирует дату из формата ISO 8601 в формат ДД.ММ.ГГГГ.

Обработка транзакций (src/processing.py)
*   filter_by_state(transactions, state='EXECUTED') — возвращает список транзакций, отфильтрованный по статусу.
*   sort_by_date(transactions, reverse=True) — сортирует транзакции по дате (по умолчанию от новых к старым).

Генерация и фильтрация данных (src/generators.py)
*   filter_by_currency(transactions, currency='USD') — фильтрует транзакции по валюте.
*   transaction_descriptions(count) — выдает описания всех транзакций из списка.
*   card_number_generator(start, end) — генерирует номера карт в диапазоне от start до end включительно,
*   в формате XXXX XXXX XXXX XXXX.

Логирование вызовов функций (src/decorators.py)
*   log(filename=None) — фабрика декоратора: при успешном вызове функции записывает в лог «имя ok», при ошибке —
*   «имя error: тип ошибки. Inputs: …».
*   Если filename не указан, лог выводится в консоль, если указан — дописывается в конец файла. 

## Пример работы

```python
from src.masks import get_mask_card_number, get_mask_account
from src.widget import get_date, mask_account_card
from src.widget import get_date
from src.generators import card_number_generator, filter_by_currency
from src.decorators import log

# 1. Маскирование данных
card = "7000792289606361"
account = "73654108430135874305"
print(f"Карта: {card} -> {get_mask_card_number(card)}")
# Вывод: Карта: 7000792289606361 -> 7000 79** **** 6361

print(f"Счет: {account} -> {get_mask_account(account)}")
# Вывод: Счет: 73654108430135874305 -> ************4305

# 2. Определение типа и конвертация даты
data_input = "MasterCard 7158300734726758"
print(f"Тип и маска: {mask_account_card(data_input)}")

iso_date = "2024-03-11T02:26:18.671407"
print(f"Дата: {iso_date} -> {get_date(iso_date)}")
# Вывод: Дата: 2024-03-11T02:26:18.671407 -> 11.03.2024

# 3. Генерация и фильтрация
print("Генерация 3 карт:")
for c in card_number_generator(1, 3):
    print(c)

# Пример фильтрации по валюте (предполагается наличие списка транзакций)
# usd_trans = filter_by_currency(transactions, 'USD')
# 4. Логирование вызовов
from src.decorators import log

@log(filename="mylog.txt")
def my_function(x, y):
    return x + y

my_function(1, 2)      # в mylog.txt появится "my_function ok"
my_function(1, "2")    # появится "my_function_error error: TypeError. Inputs: (1, '2'), {}"

@log()
def my_function_console(x, y):
    return x + y

my_function_console(1, 2)  # без файла лог печатается в консоль: "my_function_console ok"

```
## Тестирование

Проект покрыт тестами с помощью `pytest`, контроль покрытия — `pytest-cov`.

### Установка тестовых зависимостей

```bash
poetry install

```

### Запуск тестов

```bash
pytest --cov=src --cov-report=term-missing

```
### HTML-отчёт о покрытии

```bash
pytest --cov=src --cov-report=html

```