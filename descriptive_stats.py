"""Small utilities for descriptive statistics.

The functions in this module use only the Python standard library and do not
modify the input data.
"""

from collections import Counter
from statistics import median as _median
from typing import Iterable, List


def _as_numbers(values: Iterable[float]) -> List[float]:
    """Materialize and validate an iterable of numeric values."""
    numbers = list(values)
    if not numbers:
        raise ValueError("At least one value is required.")
    if any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in numbers):
        raise TypeError("All values must be integers or floats.")
    return numbers


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of a non-empty iterable."""
    numbers = _as_numbers(values)
    return sum(numbers) / len(numbers)


def median(values: Iterable[float]) -> float:
    """Return the median of a non-empty iterable."""
    return _median(_as_numbers(values))


def modes(values: Iterable[float]) -> List[float]:
    """Return every mode, sorted, or an empty list if all values are unique."""
    numbers = _as_numbers(values)
    counts = Counter(numbers)
    highest_frequency = max(counts.values())

    if highest_frequency == 1:
        return []

    return sorted(
        value for value, frequency in counts.items()
        if frequency == highest_frequency
    )


if __name__ == "__main__":
    sample = [4, 7, 7, 2, 9, 4, 7]
    print(f"Mean: {mean(sample):.2f}")
    print(f"Median: {median(sample):.2f}")
    print(f"Mode(s): {modes(sample)}")
