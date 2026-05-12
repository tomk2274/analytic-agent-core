import json
from datetime import datetime, UTC


def analyze(data: list[dict]) -> dict:
    if not data:
        return {"error": "No data provided"}

    values = [row["value"] for row in data if "value" in row]
    return {
        "count": len(values),
        "total": sum(values),
        "average": sum(values) / len(values),
        "min": min(values),
        "max": max(values),
        "timestamp": datetime.now(UTC).isoformat(),
    }


if __name__ == "__main__":
    sample = [
        {"name": "sales_q1", "value": 4200},
        {"name": "sales_q2", "value": 5800},
        {"name": "sales_q3", "value": 3900},
        {"name": "sales_q4", "value": 6100},
    ]

    result = analyze(sample)
    print(json.dumps(result, indent=2))
