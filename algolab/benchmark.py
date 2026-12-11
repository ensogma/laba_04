import argparse
import platform
from collections.abc import Callable
from math import log2
from pathlib import Path
from statistics import median
from time import perf_counter_ns

from .datasets import random_dataset
from .ordering import insertion_sort, merge_sort

SIZES = (100, 1_000, 10_000)
REPEATS = 5
SEED = 42


def _measure(sort: Callable, datasets: list[list[int]]) -> list[float]:
    times = []
    for data in datasets:
        expected = sorted(data)
        sample = data.copy()
        start = perf_counter_ns()
        result = sort(sample)
        elapsed = perf_counter_ns() - start
        if result != expected:
            raise RuntimeError(f"Ошибка сортировки {sort.__name__}")
        times.append(elapsed / 1_000_000)
    return times


def make_report() -> str:
    lines = [
        "# Сравнение сортировок",
        "",
        f"Среда измерения — {platform.python_implementation()} {platform.python_version()}, "
        f"{platform.system()} ({platform.machine()}). Время указано в миллисекундах.",
        f"Для каждого размера обе сортировки получили одни и те же {REPEATS} наборов "
        f"с seed от {SEED} до {SEED + REPEATS - 1}. Для каждого замера заранее создана копия.",
        "",
        "| Алгоритм | Размер | Минимум, мс | Медиана, мс | Максимум, мс | "
        "Рост медианы, раз | Рост по модели, раз |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    previous = {}
    for size in SIZES:
        datasets = [random_dataset(size, seed=SEED + i) for i in range(REPEATS)]
        for sort, model in ((insertion_sort, size**2), (merge_sort, size * log2(size))):
            times = _measure(sort, datasets)
            middle = median(times)
            growth = theoretical = "—"
            if sort in previous:
                last_time, last_model = previous[sort]
                growth = f"{middle / last_time:.2f}"
                theoretical = f"{model / last_model:.2f}"
            previous[sort] = middle, model
            lines.append(
                f"| {sort.__name__} | {size} | {min(times):.4f} | {middle:.4f} | "
                f"{max(times):.4f} | {growth} | {theoretical} |"
            )
    lines.extend([
        "",
        "Коэффициенты роста сравнивают соседние размеры для одной сортировки. "
        "Для случайного входа модель вставок — n² из-за сдвигов элементов, "
        "модель слияния — n·log₂(n) из-за линейной обработки каждого уровня. "
        "На измеренные отношения влияют накладные расходы Python и разброс времени запусков.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Сохранить отчёт в Markdown-файл")
    args = parser.parse_args()
    report = make_report()
    if args.output is None:
        print(report, end="")
    else:
        args.output.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
