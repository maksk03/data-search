from __future__ import annotations

from multiprocessing import freeze_support
from pathlib import Path

from data_search.benchmark import run_benchmark
from data_search.conditions import field
from data_search.engine import SearchEngine
from data_search.generator import ensure_dataset
from data_search.loader import load_csv


def main() -> None:
    dataset_path = ensure_dataset(Path("data"), 1000)
    data = load_csv(dataset_path)
    engine = SearchEngine()

    results = engine.search(
        data,
        field("city") == "Warszawa",
        strategy="indexed",
        index_field="city",
    )
    benchmark_results = run_benchmark(data, workers=2)

    print(f"Dataset: {dataset_path}")
    print(f"Records: {len(data)}")
    print(f"Warszawa results: {len(results)}")
    print(f"Benchmark rows: {len(benchmark_results)}")
    print(f"Benchmark OK: {all(result.equals_linear for result in benchmark_results)}")


if __name__ == "__main__":
    freeze_support()
    main()

