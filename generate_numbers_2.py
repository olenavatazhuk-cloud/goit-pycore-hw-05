import re
from typing import Callable, Generator


def generate_numbers(text: str) -> Generator[float, None, None]:
    """
    Аналізує текст і повертає генератор усіх відокремлених дійсних чисел
    (із дробовою частиною через крапку).
    """
    # Пояснення шаблону регулярного виразу:
    # (?<!\S) — негативний перегляд назад: перед числом має бути початок рядка або пробіл
    # \d+\.\d+ — одна або більше цифр, крапка та одна або більше цифр (відсіює "333." та "2")
    # (?=\s|$|[.,!?;:]) — позитивний перегляд вперед: після числа йде пробіл, кінець рядка або знак пунктуації
    pattern = r"(?<!\S)\d+\.\d+(?=\s|$|[.,!?;:])"

    # re.finditer знаходить збіги по черзі, що ідеально підходить для генератора
    for match in re.finditer(pattern, text):
        yield float(match.group())


def sum_profit(
    text: str, func: Callable[[str], Generator[float, None, None]]
) -> float:
    """
    Обчислює загальну суму дійсних чисел у тексті, використовуючи передану функцію-генератор.
    """
    return sum(func(text))


# Приклад використання:
if __name__ == "__main__":
    text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."

    total_income = sum_profit(text, generate_numbers)
    print(f"Загальна сума: {total_income}")  # Виведе: Загальна сума: 41.0
