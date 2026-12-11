from collections.abc import Callable
from random import randrange
from typing import Any


def _keyed(values: list[Any], key: Callable[[Any], Any] | None) -> list[tuple[Any, Any]]:
    if not isinstance(values, list):
        raise TypeError("Ожидается список")
    if key is None:
        return [(value, value) for value in values]
    if not callable(key):
        raise TypeError("key должен быть вызываемым объектом")
    return [(key(value), value) for value in values]


def insertion_sort(values: list[Any], *, key: Callable[[Any], Any] | None = None) -> list[Any]:
    """Вернуть новый список, стабильно отсортированный вставками."""
    items = _keyed(values, key)
    for i in range(1, len(items)):
        current = items[i]
        j = i
        while j > 0 and current[0] < items[j - 1][0]:
            items[j] = items[j - 1]
            j -= 1
        items[j] = current
    return [value for _, value in items]


def _merge_sort(items: list[tuple[Any, Any]]) -> list[tuple[Any, Any]]:
    if len(items) < 2:
        return items
    middle = len(items) // 2
    left = _merge_sort(items[:middle])
    right = _merge_sort(items[middle:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j][0] < left[i][0]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values: list[Any], *, key: Callable[[Any], Any] | None = None) -> list[Any]:
    """Вернуть новый список, стабильно отсортированный слиянием."""
    return [value for _, value in _merge_sort(_keyed(values, key))]


def quickselect(values: list[Any], k: int, *, key: Callable[[Any], Any] | None = None) -> Any:
    """Вернуть элемент с индексом k в порядке возрастания ключа (индексы с нуля)."""
    items = _keyed(values, key)
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("Индекс k должен быть целым числом")
    if not 0 <= k < len(items):
        raise IndexError("Индекс k вне диапазона")

    start, stop = 0, len(items)
    while True:
        pivot = items[randrange(start, stop)][0]
        lower = i = start
        upper = stop
        while i < upper:
            if items[i][0] < pivot:
                items[lower], items[i] = items[i], items[lower]
                lower += 1
                i += 1
            elif pivot < items[i][0]:
                upper -= 1
                items[i], items[upper] = items[upper], items[i]
            else:
                i += 1
        if k < lower:
            stop = lower
        elif k >= upper:
            start = upper
        else:
            return items[k][1]
