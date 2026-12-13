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
                message_err = f"{func.__name__} error: {type(exc_info).__name__}. Inputs: {args}, {kwargs}"
                if not filename:
                    print(message_err)
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(message_err + "\n")
                raise
            else:
                message_ok = f"{func.__name__} ok: {result}"
                if not filename:
                    print(message_ok)
                else:
                    with open(filename, "a", encoding="utf-8") as file:
                        file.write(message_ok + "\n")
            return result

        return wrapper

    return decorator
