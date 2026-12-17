"""Report median microseconds per operation for independent seeded runs."""
import random
from statistics import median
from time import perf_counter_ns

from min_max_heap import MinMaxHeap


def measure(size, seed):
    rng = random.Random(seed)
    keys = list(map(str, range(size)))
    values = [rng.random() for _ in keys]
    heap = MinMaxHeap()
    start = perf_counter_ns()
    for key, value in zip(keys, values):
        heap.insert(key, value)
    inserted = perf_counter_ns()
    for key, value in zip(keys, values):
        heap.update(key, new_priority=1 - value)
    updated = perf_counter_ns()
    for key in keys[::2]:
        heap.delete(key)
    deleted = perf_counter_ns()
    while len(heap):
        heap.extract_min()
    end = perf_counter_ns()
    return [(b - a) / (n * 1000) for a, b, n in [
        (start, inserted, size), (inserted, updated, size),
        (updated, deleted, size // 2), (deleted, end, size // 2)]]


if __name__ == "__main__":
    for size in (1000, 10000):
        print(size, dict(zip(["insert", "update", "delete", "extract_min"],
                             map(median, zip(*(measure(size, i) for i in range(5)))))))
