from random import Random


def random_dataset(size: int, *, seed: int | None = None) -> list[int]:
    """Сгенерировать size целых чисел из [-size, size] отдельным генератором."""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Размер набора должен быть целым числом")
    if size < 0:
        raise ValueError("Размер набора должен быть неотрицательным")
    rng = Random(seed)
    return [rng.randint(-size, size) for _ in range(size)]
