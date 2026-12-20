import numpy as np
from load_data import ROOT, load_data


def mean(values):
    return sum(values) / len(values)


def group_prices(cars, key):
    groups = {}
    for car in cars:
        groups.setdefault(car[key], []).append(car["price"])
    return {name: mean(groups[name]) for name in sorted(groups)}


def summarize(cars, measured, makes, years):
    prices = [c["price"] for c in cars]
    leader = max(makes, key=makes.get)
    ratios = [c["price"] / c["hp"] for c in measured]
    lines = [
        f"Строк в CSV: {len(cars)}",
        f"Средняя цена: {mean(prices):.2f} USD",
        f"Лидер по средней цене: {leader} ({makes[leader]:.2f} USD)",
        f"BMW минус Toyota: {makes['BMW'] - makes['Toyota']:.2f} USD",
        f"Строк с известной положительной мощностью: {len(measured)}",
        f"Средняя цена одной л. с.: {mean(ratios):.2f} USD",
    ]
    for title, groups in [("Марки", makes), ("Модельные годы", years)]:
        lines.append(f"\n{title} — средняя цена в USD")
        for name, price in groups.items():
            lines.append(f"{name}: {price:.2f}")
    return lines
