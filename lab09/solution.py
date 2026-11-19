import numpy as np

def make_hours() -> list[int]:
    """Создаёт вектор часов: от 0 до 21 с шагом 3."""
    arr = np.arange(0, 24, 3, dtype=int)
    return arr.tolist()


def vector_report(values: list[float]) -> dict:
    """Возвращает третий, последний, средний срез, каждый второй и развёрнутый вектор."""
    arr = np.asarray(values, dtype=float)
    return {
        "third": float(arr[2]),
        "last": float(arr[-1]),
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }


def change_vector(values: list[float]) -> list[float]:
    """В независимой копии заменяет индексы 2–4 на 99, затем каждый второй — на -1."""
    arr = np.asarray(values, dtype=float).copy()
    arr[2:5] = 99
    arr[::2] = -1
    return arr.tolist()


def cap_above(values: list[float], limit: float) -> list[float]:
    """Заменяет все значения, которые больше limit, на limit с помощью одной маски."""
    arr = np.asarray(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    """Переводит весь вектор температур из Цельсия в Фаренгейт без цикла."""
    arr = np.asarray(values, dtype=float)
    fahrenheit = arr * 9 / 5 + 32
    return fahrenheit.tolist()

arr = np.array([12, 27, 19, 30])
arr[arr > 25] = 25       # маска с одним условием
fahrenheit = arr * 9 / 5 + 32

vector_report([0, 3, 6, 9, 12, 15, 18, 21])
