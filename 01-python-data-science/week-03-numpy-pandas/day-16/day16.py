"""AI/ML Course - Day 16 Mini Project 16: Automated Dataset Inspector & Exporter.

Creates a sample customer dataset CSV, loads it with Pandas, prints a full
structural & statistical summary, and exports a clean Excel workbook.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "customers_sample.csv"
XLSX_PATH = BASE_DIR / "customers_report.xlsx"


def create_sample_csv(path: Path) -> None:
    df = pd.DataFrame(
        {
            "customer_id": ["C101", "C102", "C103", "C104", "C105", "C106"],
            "city": ["Ahmedabad", "Mumbai", "Delhi", "Pune", "Surat", "Bengaluru"],
            "monthly_spend": [1200, 4500, 3100, 2200, 1800, 5200],
            "tenure_months": [6, 24, 18, 12, 9, 36],
            "churned": [1, 0, 0, 0, 1, 0],
        }
    )
    df.to_csv(path, index=False)


def main() -> None:
    if not CSV_PATH.exists():
        create_sample_csv(CSV_PATH)
        print(f"Created sample CSV: {CSV_PATH.name}")

    df = pd.read_csv(CSV_PATH)

    print("===== Dataset Overview =====")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"Columns: {list(df.columns)}")
    print("\n--- First 5 Rows ---")
    print(df.head())

    print("\n--- Numeric Summary (.describe) ---")
    print(df.describe().round(2))

    df["lifetime_value"] = df["monthly_spend"] * df["tenure_months"]
    df.to_excel(XLSX_PATH, index=False)
    print(f"\nExported Excel report with 'lifetime_value' -> {XLSX_PATH.name}")


if __name__ == "__main__":
    main()
