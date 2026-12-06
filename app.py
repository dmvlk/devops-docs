"""Небольшой модуль для проверки Pylint в CI."""


def greeting(name: str) -> str:
    """Вернуть приветствие для указанного имени."""
    normalized_name = name.strip()
    return f"Привет, {name}!"
