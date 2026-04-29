from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable


class Condition:
    def __and__(self, other: "Condition") -> "AndCondition":
        return AndCondition.of(self, other)

    def __or__(self, other: "Condition") -> "OrCondition":
        return OrCondition.of(self, other)

    def __invert__(self) -> "NotCondition":
        return NotCondition(self)


@dataclass(frozen=True)
class ComparisonCondition(Condition):
    field: str
    operator: str
    value: Any

    def to_dict(self) -> dict[str, Any]:
        return {"field": self.field, "operator": self.operator, "value": self.value}


@dataclass(frozen=True)
class AndCondition(Condition):
    conditions: tuple[Condition, ...]

    @classmethod
    def of(cls, *conditions: Condition) -> "AndCondition":
        flattened = []
        for condition in conditions:
            if isinstance(condition, AndCondition):
                flattened.extend(condition.conditions)
            else:
                flattened.append(condition)
        return cls(tuple(flattened))


@dataclass(frozen=True)
class OrCondition(Condition):
    conditions: tuple[Condition, ...]

    @classmethod
    def of(cls, *conditions: Condition) -> "OrCondition":
        flattened = []
        for condition in conditions:
            if isinstance(condition, OrCondition):
                flattened.extend(condition.conditions)
            else:
                flattened.append(condition)
        return cls(tuple(flattened))


@dataclass(frozen=True)
class NotCondition(Condition):
    condition: Condition


@dataclass(frozen=True)
class Field:
    name: str

    def __eq__(self, value: Any) -> ComparisonCondition:  # type: ignore[override]
        return ComparisonCondition(self.name, "==", value)

    def __ne__(self, value: Any) -> ComparisonCondition:  # type: ignore[override]
        return ComparisonCondition(self.name, "!=", value)

    def __gt__(self, value: Any) -> ComparisonCondition:
        return ComparisonCondition(self.name, ">", value)

    def __ge__(self, value: Any) -> ComparisonCondition:
        return ComparisonCondition(self.name, ">=", value)

    def __lt__(self, value: Any) -> ComparisonCondition:
        return ComparisonCondition(self.name, "<", value)

    def __le__(self, value: Any) -> ComparisonCondition:
        return ComparisonCondition(self.name, "<=", value)

    def contains(self, value: Any) -> ComparisonCondition:
        return ComparisonCondition(self.name, "contains", value)

    def isin(self, values: Iterable[Any]) -> OrCondition:
        return OrCondition.of(*(self == value for value in values))


def field(name: str) -> Field:
    return Field(name)

