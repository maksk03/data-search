from __future__ import annotations

from pathlib import Path
from random import Random
from typing import Any

from data_search.loader import save_csv


FIRST_NAMES = [
    "Adam", "Anna", "Bartosz", "Dominik", "Ewa", "Jan", "Kamil",
    "Karolina", "Magda", "Michal", "Natalia", "Piotr", "Tomasz", "Zofia",
]
LAST_NAMES = [
    "Kowalski", "Nowak", "Wisniewski", "Zielinski", "Wojcik",
    "Kaminski", "Lewandowski", "Dabrowski", "Kaczmarek", "Mazur",
]
CITIES = ["Warszawa", "Krakow", "Wroclaw", "Gdansk", "Poznan", "Lodz", "Katowice"]
DEPARTMENTS = ["IT", "HR", "Finance", "Sales", "Marketing", "Operations", "Support"]
SKILL_LEVELS = ["junior", "mid", "senior", "lead"]


def generate_employees(count: int, seed: int = 42) -> list[dict[str, Any]]:
    if count <= 0:
        raise ValueError("Record count must be greater than 0.")

    rng = Random(seed)
    records = []

    for record_id in range(1, count + 1):
        age = rng.randint(22, 65)
        years_experience = rng.randint(0, max(0, age - 22))
        skill_level = rng.choices(SKILL_LEVELS, weights=[30, 40, 20, 10], k=1)[0]
        city = rng.choices(CITIES, weights=[20, 12, 10, 8, 8, 8, 7], k=1)[0]
        department = rng.choices(DEPARTMENTS, weights=[25, 10, 12, 18, 12, 13, 10], k=1)[0]
        is_manager = rng.random() < 0.12

        base_salary = {"junior": 5000, "mid": 8000, "senior": 12000, "lead": 16000}[skill_level]
        department_bonus = {
            "IT": 2500,
            "HR": 500,
            "Finance": 1500,
            "Sales": 1800,
            "Marketing": 1200,
            "Operations": 1000,
            "Support": 700,
        }[department]
        salary = max(4000, base_salary + department_bonus + (3000 if is_manager else 0) + rng.randint(-1000, 1500))

        records.append(
            {
                "id": record_id,
                "first_name": rng.choice(FIRST_NAMES),
                "last_name": rng.choice(LAST_NAMES),
                "age": age,
                "city": city,
                "department": department,
                "salary": salary,
                "years_experience": years_experience,
                "is_manager": is_manager,
                "skill_level": skill_level,
                "join_year": rng.randint(2010, 2025),
            }
        )

    return records


def ensure_dataset(data_dir: str | Path, count: int) -> Path:
    data_dir = Path(data_dir)
    path = data_dir / f"employees_{count}.csv"
    if path.exists():
        return path

    return save_csv(generate_employees(count), path)

