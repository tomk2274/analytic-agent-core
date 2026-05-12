import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from pathlib import Path
from collections import defaultdict

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def _save(fig: plt.Figure, filename: str) -> str:
    path = OUTPUT_DIR / filename
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"  Saved: {path}")
    return str(path)


def plot_total_by_group(data: list[dict], group_key: str, title: str, filename: str) -> str:
    totals: dict[str, float] = defaultdict(float)
    for row in data:
        totals[row.get(group_key, "unknown")] += row.get("value", 0)

    labels = sorted(totals)
    values = [totals[k] for k in labels]
    colors = plt.cm.tab10.colors[: len(labels)]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, values, color=colors, edgecolor="white", linewidth=0.8)
    ax.bar_label(bars, fmt="$%.0f", padding=4, fontsize=9)
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.set_ylabel("Total Sales ($)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, max(values) * 1.15)

    return _save(fig, filename)


def plot_monthly_trend(data: list[dict], title: str, filename: str) -> str:
    by_product: dict[str, dict[str, float]] = defaultdict(dict)
    for row in data:
        by_product[row["name"]][row["date"]] = row.get("value", 0)

    all_dates = sorted({row["date"] for row in data})
    fig, ax = plt.subplots(figsize=(10, 5))

    for product, monthly in sorted(by_product.items()):
        values = [monthly.get(d, 0) for d in all_dates]
        ax.plot(all_dates, values, marker="o", linewidth=2, markersize=5, label=product)

    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.set_ylabel("Sales ($)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.tick_params(axis="x", rotation=45)
    ax.legend(loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0)

    return _save(fig, filename)


def plot_region_pie(data: list[dict], title: str, filename: str) -> str:
    totals: dict[str, float] = defaultdict(float)
    for row in data:
        totals[row.get("region", "unknown")] += row.get("value", 0)

    labels = list(totals.keys())
    values = list(totals.values())

    fig, ax = plt.subplots(figsize=(6, 6))
    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        colors=plt.cm.Pastel1.colors[: len(labels)],
        startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    for t in autotexts:
        t.set_fontsize(10)
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)

    return _save(fig, filename)


if __name__ == "__main__":
    from agent import load_csv

    data = load_csv("data/sales_data.csv")

    print("Generating charts...")
    plot_total_by_group(data, "name",   "Total Sales by Product",  "sales_by_product.png")
    plot_total_by_group(data, "region", "Total Sales by Region",   "sales_by_region.png")
    plot_monthly_trend (data,           "Monthly Sales Trend",      "monthly_trend.png")
    plot_region_pie    (data,           "Revenue Share by Region",  "region_pie.png")
    print("Done. Charts saved to output/")
