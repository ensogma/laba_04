from typing import Any


class Stack:
    """Стек LIFO. Пустой стек ложен, pop и peek на нём вызывают IndexError."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        return self._items.pop()

    def peek(self) -> Any:
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)
