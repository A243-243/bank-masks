"""Тесты декоратора log из модуля src.decorators."""

from pathlib import Path
from typing import Any

import pytest
from pytest import CaptureFixture

from src.decorators import log


def test_log_success_console(capsys: CaptureFixture[str]) -> None:
    """Успешный вызов без файла: печатает 'имя ok' в консоль."""

    @log()
    def my_function(x: Any, y: Any) -> Any:
        return x + y

    result = my_function(1, 2)

    assert result == 3
    captured = capsys.readouterr()
    assert "my_function ok" in captured.out


def test_log_error_console(capsys: CaptureFixture[str]) -> None:
    """Ошибка без файла: печатает 'имя error: тип. Inputs: ...' и пробрасывает исключение."""

    @log()
    def my_function_error(x: Any, y: Any) -> Any:
        return x + y

    with pytest.raises(TypeError):
        my_function_error(1, "2")

    captured = capsys.readouterr()
    assert "my_function_error error: TypeError" in captured.out
    assert "Inputs: (1, '2'), {}" in captured.out


def test_log_success_file(tmp_path: Path) -> None:
    """Успешный вызов с файлом: строка 'имя ok' дописывается в файл."""

    log_file = tmp_path / "log.txt"

    @log(filename=str(log_file))
    def my_function(x: Any, y: Any) -> Any:
        return x + y

    result = my_function(1, 2)

    assert result == 3
    content = log_file.read_text(encoding="utf-8")
    assert "my_function ok" in content


def test_log_error_file(tmp_path: Path) -> None:
    """Ошибка с файлом: строка с типом ошибки и аргументами дописывается в файл."""

    log_file = tmp_path / "log.txt"

    @log(filename=str(log_file))
    def my_function_error(x: Any, y: Any) -> Any:
        return x + y

    with pytest.raises(TypeError):
        my_function_error(1, "2")

    content = log_file.read_text(encoding="utf-8")
    assert "my_function_error error: TypeError" in content
    assert "Inputs: (1, '2'), {}" in content
