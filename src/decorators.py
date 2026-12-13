from functools import wraps
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def log(filename: str | None = None) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Декоратор логирует информацию о запуске функции в консоль
    (или в файл, если указать имя файла в качестве параметра)."""

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            try:
                result = func(*args, **kwargs)
            except Exception as exc_info:
                if not filename:
                    print(f"При вызове функции {func.__name__} с переданными позиционными аргументами {args} "
                          f"и именованными аргументами {kwargs} произошла ошибка: {type(exc_info).__name__}")
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(f"При вызове функции {func.__name__} с переданными позиционными "
                                   f"аргументами {args} и именованными аргументами {kwargs} "
                                   f"произошла ошибка: {type(exc_info).__name__}\n")
                raise
            else:
                if not filename:
                    print(f"Функция {func.__name__} успешно завершила работу с результатом: {result}")
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(f"Функция {func.__name__} успешно завершила работу с результатом: {result}\n")
            return result

        return wrapper

    return decorator
