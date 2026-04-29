from __future__ import annotations

from typing import Any

from data_search.conditions import (
    AndCondition,
    ComparisonCondition,
    Condition,
    NotCondition,
    OrCondition,
)
from data_search.strategies import IndexedSearchStrategy, LinearSearchStrategy, ParallelSearchStrategy


def record_key(record: dict[str, Any]) -> Any:
    if "id" in record:
        return ("id", record["id"])
    return tuple(sorted(record.items()))


class SearchEngine:
    def available_strategies(self) -> list[str]:
        return ["indexed", "linear", "parallel"]

    def create_strategy(self, name: str, **options: Any):
        if name == "linear":
            return LinearSearchStrategy()
        if name == "indexed":
            return IndexedSearchStrategy(index_field=options.get("index_field", "id"))
        if name == "parallel":
            return ParallelSearchStrategy(workers=options.get("workers", 4))
        raise ValueError(f"Unknown strategy: {name}")

    def search(
        self,
        data: list[dict[str, Any]],
        condition: Condition,
        strategy: str = "linear",
        **strategy_options: Any,
    ) -> list[dict[str, Any]]:
        return self._execute(data, condition, strategy, strategy_options)

    def _execute(
        self,
        data: list[dict[str, Any]],
        condition: Condition,
        strategy_name: str,
        strategy_options: dict[str, Any],
    ) -> list[dict[str, Any]]:
        if isinstance(condition, ComparisonCondition):
            strategy = self.create_strategy(strategy_name, **strategy_options)
            return strategy.search(data, condition.to_dict())

        if isinstance(condition, AndCondition):
            matching_keys: set[Any] | None = None
            for child in condition.conditions:
                child_keys = {
                    record_key(record)
                    for record in self._execute(data, child, strategy_name, strategy_options)
                }
                matching_keys = child_keys if matching_keys is None else matching_keys & child_keys
            if matching_keys is None:
                return []
            return [record for record in data if record_key(record) in matching_keys]

        if isinstance(condition, OrCondition):
            matching_keys: set[Any] = set()
            for child in condition.conditions:
                matching_keys.update(
                    record_key(record)
                    for record in self._execute(data, child, strategy_name, strategy_options)
                )
            return [record for record in data if record_key(record) in matching_keys]

        if isinstance(condition, NotCondition):
            excluded_keys = {
                record_key(record)
                for record in self._execute(data, condition.condition, strategy_name, strategy_options)
            }
            return [record for record in data if record_key(record) not in excluded_keys]

        raise TypeError(f"Unsupported condition: {type(condition).__name__}")

