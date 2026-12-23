import csv
from pathlib import Path


def load_records(csv_path: str | Path) -> list[dict]:
    path = Path(csv_path)
    records: list[dict] = []

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                year_raw = row["Year"].strip()
                if not year_raw or year_raw.upper() == "N/A":
                    continue
                year = int(float(year_raw))
                genre = row["Genre"].strip()
                platform = row["Platform"].strip()
                na_sales = float(row["NA_Sales"])
                eu_sales = float(row["EU_Sales"])
                jp_sales = float(row["JP_Sales"])
                other_sales = float(row["Other_Sales"])
                global_sales = float(row["Global_Sales"])
            except (KeyError, ValueError, TypeError):
                continue

            if not genre or global_sales < 0:
                continue

            records.append(
                {
                    "year": year,
                    "genre": genre,
                    "platform": platform,
                    "na_sales": na_sales,
                    "eu_sales": eu_sales,
                    "jp_sales": jp_sales,
                    "other_sales": other_sales,
                    "global_sales": global_sales,
                    "na_eu_sales": na_sales + eu_sales,
                }
            )

    return records
