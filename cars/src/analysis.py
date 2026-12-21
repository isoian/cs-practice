import numpy as np
from charts import draw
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


def numpy_stats(cars, measured):
    values = np.array([c["price"] for c in cars])
    above_average = values[values > values.mean()]
    table = np.array([[c["hp"], c["price"]] for c in measured])
    return [
        "\nNumPy",
        f"Форма массива цен: {values.shape}",
        f"Средняя цена: {values.mean():.2f} USD, максимум: {values.max()} USD",
        f"Выше среднего: {len(above_average)}",
        f"Форма таблицы: {table.shape}",
        "Первые три пары (л. с., USD):",
        str(table[:3, :2]),
        f"Корреляция мощности и цены: {np.corrcoef(table.T)[0, 1]:.3f}",
    ]


def main():
    cars = load_data()
    measured = [c for c in cars if c["hp"] and c["hp"] > 0]
    makes = group_prices(cars, "make")
    years = group_prices(cars, "year")
    lines = summarize(cars, measured, makes, years) + numpy_stats(cars, measured)
    text = "\n".join(lines)
    print(text)
    draw(cars, measured, makes, years)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/answers.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
