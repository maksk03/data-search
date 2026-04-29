from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor, as_completed
from operator import eq, ge, gt, le, lt, ne
from typing import Any, Callable


OPERATOR_MAP: dict[str, Callable[[Any, Any], bool]] = {
    "==": eq,
    "=": eq,
    "!=": ne,
    ">": gt,
    ">=": ge,
    "<": lt,
    "<=": le,
    "contains": lambda actual, expected: actual is not None and expected in actual,
}


def filter_data(data: list[dict[str, Any]], condition: dict[str, Any]) -> list[dict[str, Any]]:
    field = condition["field"]
    operator_symbol = condition["operator"]
    expected_value = condition["value"]

    if operator_symbol not in OPERATOR_MAP:
        raise ValueError(f"Unsupported operator: {operator_symbol}")

    operation = OPERATOR_MAP[operator_symbol]
    results = []

    for record in data:
        actual_value = record.get(field)
        try:
            if operation(actual_value, expected_value):
                results.append(record)
        except Exception:
            pass

    return results


class LinearSearchStrategy:
    def search(self, data: list[dict[str, Any]], condition: dict[str, Any]) -> list[dict[str, Any]]:
        return filter_data(data, condition)


class IndexedSearchStrategy:
    def __init__(self, index_field: str):
        self.index_field = index_field
        self.index: dict[Any, list[dict[str, Any]]] = {}
        self.index_built = False

    def build_index(self, data: list[dict[str, Any]]) -> None:
        self.index.clear()
        for record in data:
            key = record.get(self.index_field)
            self.index.setdefault(key, []).append(record)
        self.index_built = True

    def search(self, data: list[dict[str, Any]], condition: dict[str, Any]) -> list[dict[str, Any]]:
        if not self.index_built:
            self.build_index(data)

        if condition["field"] == self.index_field and condition["operator"] in {"==", "="}:
            return self.index.get(condition["value"], [])

        return filter_data(data, condition)


def partition_data(data: list[dict[str, Any]], num_partitions: int) -> list[list[dict[str, Any]]]:
    if num_partitions <= 0:
        raise ValueError("workers must be greater than 0")
    if not data:
        return []

    num_partitions = min(num_partitions, len(data))
    base_size = len(data) // num_partitions
    remainder = len(data) % num_partitions
    partitions = []
    start = 0

    for index in range(num_partitions):
        size = base_size + (1 if index < remainder else 0)
        end = start + size
        partitions.append(data[start:end])
        start = end

    return partitions


def filter_partition(partition: list[dict[str, Any]], condition: dict[str, Any]) -> list[dict[str, Any]]:
    return filter_data(partition, condition)


class ParallelSearchStrategy:
    def __init__(self, workers: int = 4):
        if workers <= 0:
            raise ValueError("workers must be greater than 0")
        self.workers = workers

    def search(self, data: list[dict[str, Any]], condition: dict[str, Any]) -> list[dict[str, Any]]:
        if not data:
            return []

        partitions = partition_data(data, self.workers)
        results: list[dict[str, Any]] = []

        with ProcessPoolExecutor(max_workers=self.workers) as executor:
            futures = [executor.submit(filter_partition, partition, condition) for partition in partitions]
            for future in as_completed(futures):
                results.extend(future.result())

        return results

