"""Сравнение цен в часы прогнозируемых максимумов потребления за 2025 год."""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
REGIONS = {
    "33_kyrov": "Кировская область",
    "37_kurgan": "Курганская область",
    "71_tumen": "Тюменская область",
    "75_chelyabinsk": "Челябинская область",
    "94_udmurtya": "Удмуртия",
}


def daily_prices(region, forecasts):
    """На входе почасовые date, hour, prediction и необязательный plan_dispatcher."""
    forecasts = forecasts.copy()
    forecasts["timestamp"] = forecasts.date + pd.to_timedelta(forecasts.hour, unit="h")
    expected = pd.date_range("2025-01-01", "2026-01-01", inclusive="left", freq="h")
    if not pd.DatetimeIndex(forecasts.timestamp).sort_values().equals(expected[expected.hour < 23]):
        raise ValueError(f"{region}: ожидаются часы 0–22 за каждый день 2025 года")

    source = pd.read_csv(ROOT / "data/clean" / f"{region}.csv", parse_dates=["date"])
    data = forecasts.join(source.set_index("date")[["planned_consumption", "average_price"]],
                          on="timestamp", validate="one_to_one")
    if data[["planned_consumption", "prediction", "average_price"]].isna().any().any() or (
        data.average_price <= 0
    ).any():
        raise ValueError(f"{region}: пропуск данных или неположительная цена")

    if "plan_dispatcher" in data and not data.plan_dispatcher.eq(data.planned_consumption).all():
        raise ValueError(f"{region}: план в прогнозах отличается от data/clean")

    def rank(column):
        return data.sort_values([column, "hour"], ascending=[False, True]).groupby("date")

    plan = rank("planned_consumption").first()
    model = rank("prediction")
    daily = pd.DataFrame({"plan_hour": plan.hour, "plan_price": plan.average_price})
    for i in range(3):
        choice = model.nth(i).set_index("date")
        daily[f"hour_{i+1}"] = choice.hour
        daily[f"price_{i+1}"] = choice.average_price
    prices = daily[["price_1", "price_2", "price_3"]]
    for stat in ("min", "mean", "max"):
        daily[stat + "_price"] = prices.agg(stat, axis=1)
    for key in [*prices.columns, "min_price", "mean_price", "max_price"]:
        delta = daily[key] - daily.plan_price
        daily[key + "_delta"] = delta
        daily[key + "_pct"] = 100 * delta / daily.plan_price
    return daily.sort_index()


def summary(daily):
    result = {"days": len(daily)}
    for mode, key in [("top1", "price_1"), ("top3", "mean_price")]:
        delta = daily[key + "_delta"]
        result[mode + "_rub_mwh"] = delta.mean()
        result[mode + "_pct"] = daily[key + "_pct"].mean()
        result[mode + "_win_pct"] = 100 * (delta > 0).mean()
    return result


def plots(days, metrics, model, out):
    blue, orange = "#176795", "#c94c1c"
    fig, axes = plt.subplots(5, 1, figsize=(15, 13), sharex=True, layout="constrained")
    fig.suptitle("Цены в прогнозируемые часы пик за 2025 год, руб./МВт·ч", fontsize=17)
    for ax, (region, d) in zip(axes, days.items()):
        ax.fill_between(d.index, d.min_price, d.max_price, color="#79cbb8", alpha=.65,
                        label=f"Диапазон топ-3 {model}")
        ax.plot(d.plan_price, color=blue, lw=1.2, label="Диспетчер")
        ax.plot(d.price_1, color=orange, lw=.9, label=f"Топ-1 {model}")
        ax.set_title(REGIONS[region], loc="left")
        ax.grid(alpha=.18)
        ax.margins(x=.005)
    axes[0].legend(ncol=3, loc="lower right", bbox_to_anchor=(1, 1), frameon=False)
    axes[-1].xaxis.set_major_locator(mdates.MonthLocator())
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    fig.savefig(out / "prices.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    for mode, shift, color, label in [("top1", -.19, blue, "Топ-1"),
                                      ("top3", .19, orange, "Среднее топ-3")]:
        bars = ax.barh([i + shift for i in range(len(days))], metrics[mode + "_win_pct"],
                       height=.35, label=label, color=color)
        ax.bar_label(bars, fmt="%.1f%%", padding=5)
    ax.set_yticks(range(len(days)), REGIONS.values())
    ax.invert_yaxis()
    ax.set_xlim(0, 46)
    ax.set_title(f"Доля дней, когда цена {model} выше цены диспетчера за 2025 год", pad=14)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.07), ncol=2, frameon=False)
    fig.savefig(out / "wins.png", dpi=150)
    plt.close(fig)

    fig, axes = plt.subplots(2, 3, figsize=(12, 8), layout="constrained")
    fig.suptitle("Цены в часы максимума нагрузки за 2025 год, руб./МВт·ч", fontsize=16)
    for ax, (region, d) in zip(axes.flat, days.items()):
        limit = max(d.plan_price.max(), d.price_1.max()) * 1.05
        ax.plot([0, limit], [0, limit], "--", color="#647485", lw=1)
        ax.scatter(d.plan_price, d.price_1, s=12, alpha=.6,
                   c=(d.price_1 > d.plan_price).map({True: orange, False: blue}))
        ax.set(xlim=(0, limit), ylim=(0, limit), title=REGIONS[region], aspect="equal")
    axes[-1, -1].axis("off")
    axes[-1, -1].text(.05, .55, f"Каждая точка — один день.\nНад прямой цена {model} больше\nцены диспетчера.",
                      fontsize=13, linespacing=1.6)
    fig.supxlabel("Диспетчер")
    fig.supylabel(f"Топ-1 {model}")
    fig.savefig(out / "scatter.png", dpi=150)
    plt.close(fig)


def evaluate(forecasts, model, out):
    out.mkdir(exist_ok=True)
    days = {region: daily_prices(region, forecasts[region]) for region in REGIONS}
    metrics = pd.DataFrame({r: summary(d) for r, d in days.items()}).T
    metrics["days"] = metrics.days.astype(int)
    plots(days, metrics, model, out)
    combined = pd.concat(days, names=["region", "date"])
    metrics.loc["all"] = summary(combined)
    metrics.to_csv(out / "summary.csv", index_label="region", float_format="%.6f")
    combined.to_csv(out / "daily.csv", float_format="%.6f")
