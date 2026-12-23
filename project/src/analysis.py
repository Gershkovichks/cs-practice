from collections import defaultdict
from pathlib import Path
import numpy as np

from load_data import load_records


def total_metric(records: list[dict], key: str) -> float:
    return sum(r[key] for r in records)


def average_metric(records: list[dict], key: str) -> float:
    if not records:
        return 0.0
    return total_metric(records, key) / len(records)


def group_sum(records: list[dict], group_key: str, value_key: str) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for r in records:
        totals[r[group_key]] += r[value_key]
    return dict(totals)


def top_group(grouped: dict[str, float]) -> tuple[str, float]:
    return max(grouped.items(), key=lambda item: item[1])


def run_numpy_block(records: list[dict]) -> dict:
    values = np.array([r["global_sales"] for r in records], dtype=float)
    table = np.array([[r["na_sales"], r["eu_sales"]] for r in records], dtype=float)

    mean_val = float(values.mean()) if values.size else 0.0
    max_val = float(values.max()) if values.size else 0.0
    above_average = values[values > mean_val]

    print("NumPy values.shape:", values.shape)
    print(f"NumPy mean={mean_val:.4f}, max={max_val:.2f}")
    print("NumPy above_average count:", len(above_average))
    print("NumPy table.shape:", table.shape)
    print("NumPy table[:3, :2]:\n", table[:3, :2])

    return {
        "shape": values.shape,
        "mean": mean_val,
        "max": max_val,
        "above_avg_count": len(above_average),
        "table_shape": table.shape,
    }


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    records = load_records(project_root / "data" / "source.csv")

    total_global = total_metric(records, "global_sales")
    avg_global = average_metric(records, "global_sales")
    avg_na_eu = average_metric(records, "na_eu_sales")

    by_genre = group_sum(records, "genre", "global_sales")
    by_year = group_sum(records, "year", "global_sales")

    top_genre, top_genre_val = top_group(by_genre)
    top_year, top_year_val = top_group(by_year)

    action_val = by_genre.get("Action", 0.0)
    sports_val = by_genre.get("Sports", 0.0)

    np_stats = run_numpy_block(records)

    lines = [
        f"Строк в файле: {len(records)}",
        f"Суммарные мировые продажи: {total_global:.2f} млн",
        f"Средние мировые продажи на игру: {avg_global:.4f} млн",
        f"Самый продаваемый жанр: {top_genre} ({top_genre_val:.2f} млн)",
        f"Пиковый год продаж: {top_year} ({top_year_val:.2f} млн)",
        f"Сравнение жанров: Action = {action_val:.2f} млн, Sports = {sports_val:.2f} млн",
        f"Средняя сумма NA_Sales + EU_Sales: {avg_na_eu:.4f} млн",
        f"NumPy: shape={np_stats['shape']}, выше среднего={np_stats['above_avg_count']}, "
        f"max={np_stats['max']:.2f}, table_shape={np_stats['table_shape']}",
    ]

    output_text = "\n".join(lines) + "\n"
    print("\n" + output_text)

    out_path = project_root / "results" / "answers.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output_text, encoding="utf-8")


if __name__ == "__main__":
    main()
