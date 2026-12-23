from pathlib import Path
import matplotlib.pyplot as plt

from analysis import group_sum
from load_data import load_records


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    records = load_records(root / "data" / "source.csv")
    out_dir = root / "charts"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Линия по годам
    by_year = group_sum(records, "year", "global_sales")
    years = sorted(by_year)
    fig, ax = plt.subplots()
    ax.plot(years, [by_year[y] for y in years], marker="o", markersize=3)
    ax.set_title("Мировые продажи игр по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Продажи, млн копий")
    fig.savefig(out_dir / "yearly_sales.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы по жанрам (ось с 0)
    by_genre = group_sum(records, "genre", "global_sales")
    genres = sorted(by_genre, key=lambda k: by_genre[k], reverse=True)
    fig, ax = plt.subplots()
    ax.bar(genres, [by_genre[g] for g in genres])
    ax.set_ylim(bottom=0)
    ax.set_title("Мировые продажи по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Продажи, млн копий")
    plt.xticks(rotation=35, ha="right")
    fig.savefig(out_dir / "by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма мировых продаж (срез до 5 млн)
    sales_clip = [r["global_sales"] for r in records if r["global_sales"] <= 5.0]
    fig, ax = plt.subplots()
    ax.hist(sales_clip, bins=25)
    ax.set_title("Распределение мировых продаж (до 5 млн)")
    ax.set_xlabel("Продажи, млн копий")
    ax.set_ylabel("Число игр")
    fig.savefig(out_dir / "sales_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Scatter: NA_Sales vs EU_Sales
    na = [r["na_sales"] for r in records]
    eu = [r["eu_sales"] for r in records]
    fig, ax = plt.subplots()
    ax.scatter(na, eu, alpha=0.35, s=10)
    ax.set_title("Продажи в Северной Америке vs Европа")
    ax.set_xlabel("NA_Sales, млн")
    ax.set_ylabel("EU_Sales, млн")
    fig.savefig(out_dir / "na_vs_eu.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
