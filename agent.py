import json
import csv
from datetime import datetime, UTC
from pathlib import Path


def load_csv(filepath: str) -> list[dict]:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"CSV not found: {filepath}")

    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if "value" in row:
                row["value"] = float(row["value"])
            rows.append(row)
    return rows


def analyze(data: list[dict]) -> dict:
    if not data:
        return {"error": "No data provided"}

    values = [row["value"] for row in data if "value" in row]
    return {
        "count": len(values),
        "total": round(sum(values), 2),
        "average": round(sum(values) / len(values), 2),
        "min": min(values),
        "max": max(values),
        "timestamp": datetime.now(UTC).isoformat(),
    }


def analyze_by_group(data: list[dict], group_key: str) -> dict[str, dict]:
    groups: dict[str, list[dict]] = {}
    for row in data:
        key = row.get(group_key, "unknown")
        groups.setdefault(key, []).append(row)
    return {key: analyze(rows) for key, rows in sorted(groups.items())}


if __name__ == "__main__":
    data = load_csv("data/sales_data.csv")

    print("=== Overall Summary ===")
    print(json.dumps(analyze(data), indent=2))

    print("\n=== By Product ===")
    print(json.dumps(analyze_by_group(data, "name"), indent=2))

    print("\n=== By Region ===")
    print(json.dumps(analyze_by_group(data, "region"), indent=2))
