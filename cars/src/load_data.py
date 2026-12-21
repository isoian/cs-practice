import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_data():
    cars = []
    with (ROOT / "data/source.csv").open(encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            cars.append({
                "make": row["Make"],
                "year": int(row["Year"]),
                "price": int(row["MSRP"]),
                "hp": int(row["Engine HP"]) if row["Engine HP"] else None,
            })
    return cars
