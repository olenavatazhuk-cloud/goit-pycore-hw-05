from typing import Callable


def caching_fibonacci() -> Callable[[int], int]:
    """
    Створює та повертає функцію для обчислення чисел Фібоначчі
    з використанням замикання та кешування (мемоізації).
    """
    # Словник для зберігання вже обчислених значень (лексичний контекст)
    cache: dict[int, int] = {}

    def fibonacci(n: int) -> int:
        """
        Рекурсивно обчислює n-те число Фібоначчі з використанням кешу.
        """
        # Базові випадки рекурсії
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Повертаємо значення з кешу, якщо воно вже було обчислене раніше
        if n in cache:
            return cache[n]

        # Рекурсивно обчислюємо, зберігаємо у кеш і повертаємо результат
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


# Приклад використання:
if __name__ == "__main__":
    # Отримуємо функцію fibonacci
    fib = caching_fibonacci()

    # Використовуємо функцію fibonacci для обчислення чисел Фібоначчі
    print(fib(10))  # Виведе 55
    print(fib(15))  # Виведе 610
