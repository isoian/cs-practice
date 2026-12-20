import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from load_data import ROOT

blue = "#165987"
orange = "#cf582c"


def plot(title, x, y):
    fig, ax = plt.subplots(figsize=(9, 4.8), layout="constrained")
    ax.set_title(title, loc="left", weight="bold", fontsize=15, pad=15)
    ax.set(xlabel=x, ylabel=y)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=.2)
    return fig, ax


def save(fig, name):
    fig.savefig(ROOT / "charts" / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw(cars, measured, makes, years):
    (ROOT / "charts").mkdir(exist_ok=True)
    fig, ax = plot("Средняя цена по модельным годам", "Модельный год", "Тысяч USD")
    ax.plot(list(years), [p / 1000 for p in years.values()], color=blue, marker="o")
    save(fig, "years.png")

    names = sorted(makes, key=makes.get)[-10:]
    fig, ax = plot("10 марок с самой высокой средней ценой", "Тысяч USD", "Марка")
    bars = ax.barh(names, [makes[n] / 1000 for n in names], color=[blue]*9 + [orange])
    ax.bar_label(bars, fmt="%.1f", padding=4)
    ax.set_xlim(0, max(makes.values()) / 1000 * 1.15)
    save(fig, "makes.png")

    prices = [c["price"] for c in cars]
    fig, ax = plot("Распределение цен", "Цена, USD (логарифмическая шкала)", "Число записей")
    ax.hist(prices, bins=np.geomspace(min(prices), max(prices), 35),
            color=blue, edgecolor="white")
    ax.set_xscale("log")
    save(fig, "prices.png")

    fig, ax = plot("Мощность двигателя и цена", "Мощность, л. с.", "Цена, USD (логарифмическая шкала)")
    ax.scatter([c["hp"] for c in measured], [c["price"] for c in measured],
               s=10, alpha=.25, color=blue, linewidths=0)
    ax.set_yscale("log")
    save(fig, "power.png")
