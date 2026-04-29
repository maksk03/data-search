from __future__ import annotations

import csv
from pathlib import Path
from typing import Any


INT_FIELDS = {"id", "age", "salary", "years_experience", "join_year"}
BOOL_FIELDS = {"is_manager"}


def convert_value(field_name: str, value: str) -> Any:
    if field_name in INT_FIELDS:
        return int(value)
    if field_name in BOOL_FIELDS:
        return value.strip().lower() in {"true", "1", "yes", "tak"}
    return value


def load_csv(path: str | Path) -> list[dict[str, Any]]:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    with path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            {key: convert_value(key, value) for key, value in row.items()}
            for row in reader
        ]


def save_csv(records: list[dict[str, Any]], path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not records:
        path.write_text("", encoding="utf-8")
        return path

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    return path

