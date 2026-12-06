"""Декоратор log: логирует имя функции и результат её выполнения
(успех или ошибку с типом ошибки и аргументами) в файл или консоль."""


def log(filename=None):
    """Оборачивает функцию, при успехе записывая в лог 'имя' 'ok
    или 'имя' 'error: тип ошибки. Inputs: ...` при падении."""

    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
                message = f"{func.__name__} ok"
                if filename is None:
                    print(message)
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(message + "\n")
                return result
            except Exception as error:
                message = f"{func.__name__} error: {type(error).__name__}. Inputs: {args}, {kwargs}"
                if filename is None:
                    print(message)
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(message + "\n")
                raise
        return wrapper
    return decorator
