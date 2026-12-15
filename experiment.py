"""this is the comparison-count experiment: 4 sizes x 3 orders x 2 sorts
the counter is RESET BEFORE EVERY RUN and both sorts get the SAME INPUT. note:: run: python experiment.py"""

import random
from models import Request
from sorting import insertion_sort, merge_sort, reset_comparisons, get_comparisons

SEED = 222      # the fixed seed, stated in the report
SIZES = [50, 100, 200, 400]


def make_ascending(n: int) -> list:
    """builds n synthetic requests with IDs 1 to n and minutes 1 to n"""
    return [Request(i, f"Synthetic {i}", "Wi-Fi", "Synthetic record", i)
            for i in range(1, n + 1)]


def run() -> None:
    """runs both sorts on all 12 datasets and prints one table"""
    random.seed(SEED)
    print(f"Random seed: {SEED}")
    print(f"{'n':>5} {'order':<11} {'insertion':>10} {'merge':>7}")
    for n in SIZES:
        ascending = make_ascending(n)
        descending = ascending[::-1]
        shuffled = ascending[:]
        random.shuffle(shuffled)
        for name, data in (("ascending", ascending), ("descending", descending),
                           ("shuffled", shuffled)):
            reset_comparisons()
            insertion_sort(data[:])
            insertion_count = get_comparisons()
            reset_comparisons()
            merge_sort(data[:])
            merge_count = get_comparisons()
            print(f"{n:>5} {name:<11} {insertion_count:>10} {merge_count:>7}")


if __name__ == "__main__":
    run()