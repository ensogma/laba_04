def _magnitudes(a: int, b: int) -> tuple[int, int]:
    for number in (a, b):
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Аргументы НОД должны быть целыми числами")
    return abs(a), abs(b)


def gcd_iterative(a: int, b: int) -> int:
    """Вернуть неотрицательный НОД, включая НОД(0, 0) = 0."""
    a, b = _magnitudes(a, b)
    while b:
        a, b = b, a % b
    return a


def _euclid(a: int, b: int) -> int:
    if b == 0:
        return a
    return _euclid(b, a % b)


def gcd_recursive(a: int, b: int) -> int:
    """Вычислить НОД рекурсивно. Нецелые аргументы и bool вызывают TypeError."""
    a, b = _magnitudes(a, b)
    return _euclid(a, b)
