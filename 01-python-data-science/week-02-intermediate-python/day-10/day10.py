"""AI/ML Course - Day 10 Mini Project 10: CSV Dataset Analyzer & JSON Exporter.

1. Creates a sample `ai_experiments.csv` dataset if not present
2. Reads experiments using `csv.DictReader`
3. Computes average accuracy, best experiment, and per-model summary
4. Exports the final report as `experiment_report.json`
"""

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "ai_experiments.csv"
JSON_REPORT_PATH = BASE_DIR / "experiment_report.json"


def create_sample_csv(path: Path) -> None:
    sample_rows = [
        {"exp_id": "exp_01", "model": "LogisticRegression", "accuracy": 0.79, "latency_ms": 12},
        {"exp_id": "exp_02", "model": "RandomForest", "accuracy": 0.87, "latency_ms": 34},
        {"exp_id": "exp_03", "model": "XGBoost", "accuracy": 0.91, "latency_ms": 28},
        {"exp_id": "exp_04", "model": "RandomForest", "accuracy": 0.89, "latency_ms": 31},
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["exp_id", "model", "accuracy", "latency_ms"])
        writer.writeheader()
        writer.writerows(sample_rows)


def analyze_experiments(csv_path: Path) -> dict:
    records = []
    with csv_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            records.append(
                {
                    "exp_id": row["exp_id"],
                    "model": row["model"],
                    "accuracy": float(row["accuracy"]),
                    "latency_ms": int(row["latency_ms"]),
                }
            )

    best = max(records, key=lambda r: r["accuracy"])
    avg_acc = sum(r["accuracy"] for r in records) / len(records)

    return {
        "total_experiments": len(records),
        "average_accuracy": round(avg_acc, 4),
        "best_experiment": best,
        "experiments": records,
    }


def main() -> None:
    if not CSV_PATH.exists():
        create_sample_csv(CSV_PATH)
        print(f"Created sample dataset: {CSV_PATH.name}")

    report = analyze_experiments(CSV_PATH)

    with JSON_REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("===== Experiment Report =====")
    print(f"Total Runs : {report['total_experiments']}")
    print(f"Avg Acc    : {report['average_accuracy']:.2%}")
    print(f"Best Model : {report['best_experiment']['model']} ({report['best_experiment']['accuracy']:.2%})")
    print(f"Saved JSON : {JSON_REPORT_PATH.name}")


if __name__ == "__main__":
    main()
