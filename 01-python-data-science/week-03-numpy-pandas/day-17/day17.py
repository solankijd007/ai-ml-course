"""AI/ML Course - Day 17 Mini Project 17: Messy Sales Dataset Cleaner.

Takes a dirty sales table (duplicates, spaces, invalid prices, missing cities,
and bad dates) and produces a clean ML-ready CSV dataset.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CLEAN_CSV = BASE_DIR / "cleaned_sales.csv"


def load_messy_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Order ID": ["O1", "O2", "O2", "O3", "O4", "O5", None],
            "Customer City": ["  ahmedabad ", "mumbai", "mumbai", None, " SURAT", "delhi ", "pune"],
            "Amount": ["1500", "2200", "2200", "invalid", "1800", None, "900"],
            "Order Date": ["2026-12-01", "2026-12-02", "2026-12-02", "2026-12-03", "bad-date", "2026-12-05", "2026-12-06"],
        }
    )


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    # 1. Standardize column names
    df = df.rename(
        columns={
            "Order ID": "order_id",
            "Customer City": "city",
            "Amount": "amount",
            "Order Date": "order_date",
        }
    )

    # 2. Drop rows without order_id & remove duplicate rows
    df = df.dropna(subset=["order_id"]).drop_duplicates()

    # 3. Clean text column
    df["city"] = df["city"].fillna("Unknown").str.strip().str.title()

    # 4. Convert amount safely & fill missing with median
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["amount"] = df["amount"].fillna(df["amount"].median())

    # 5. Parse dates safely
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    return df.reset_index(drop=True)


def main() -> None:
    raw = load_messy_data()
    print("===== BEFORE CLEANING =====")
    print(raw)
    print("\nMissing counts:\n", raw.isna().sum())

    cleaned = clean_sales(raw)
    print("\n===== AFTER CLEANING =====")
    print(cleaned)
    print("\nDtypes:\n", cleaned.dtypes)

    cleaned.to_csv(CLEAN_CSV, index=False)
    print(f"\nSaved clean dataset -> {CLEAN_CSV.name}")


if __name__ == "__main__":
    main()
