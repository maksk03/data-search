from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from time import perf_counter
from typing import Any

from data_search.conditions import field
from data_search.engine import SearchEngine


@dataclass(frozen=True)
class BenchmarkCase:
    name: str
    condition: Any
    index_field: str


@dataclass(frozen=True)
class BenchmarkResult:
    case_name: str
    strategy: str
    elapsed_seconds: float
    result_count: int
    equals_linear: bool


def default_cases() -> list[BenchmarkCase]:
    return [
        BenchmarkCase("city_eq_warszawa", field("city") == "Warszawa", "city"),
        BenchmarkCase("salary_gt_12000", field("salary") > 12000, "salary"),
        BenchmarkCase("it_high_salary", (field("department") == "IT") & (field("salary") > 12000), "department"),
        BenchmarkCase("surname_contains_ski", field("last_name").contains("ski"), "last_name"),
    ]


def ids(records: list[dict[str, Any]]) -> list[Any]:
    return sorted(record.get("id") for record in records)


def run_benchmark(data: list[dict[str, Any]], workers: int = 2) -> list[BenchmarkResult]:
    engine = SearchEngine()
    results: list[BenchmarkResult] = []

    for case in default_cases():
        baseline = engine.search(data, case.condition, strategy="linear")
        baseline_ids = ids(baseline)

        for strategy in engine.available_strategies():
            options: dict[str, Any] = {}
            if strategy == "indexed":
                options["index_field"] = case.index_field
            if strategy == "parallel":
                options["workers"] = workers

            start = perf_counter()
            records = engine.search(data, case.condition, strategy=strategy, **options)
            elapsed = perf_counter() - start

            results.append(
                BenchmarkResult(
                    case_name=case.name,
                    strategy=strategy,
                    elapsed_seconds=elapsed,
                    result_count=len(records),
                    equals_linear=ids(records) == baseline_ids,
                )
            )

    return results


def save_benchmark_csv(results: list[BenchmarkResult], path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(asdict(results[0]).keys()))
        writer.writeheader()
        writer.writerows(asdict(result) for result in results)
    return path

