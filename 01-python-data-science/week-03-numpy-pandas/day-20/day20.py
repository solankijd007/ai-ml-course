"""AI/ML Course - Day 20 Mini Project 20: Monthly Sales & ML Feature Prep Pipeline.

Prepares raw transactional data by:
1. Generating a Monthly Sales Report (for analytics)
2. Encoding categorical columns into numeric ML-ready features
"""

import pandas as pd


def main() -> None:
    df = pd.DataFrame(
        {
            "order_date": ["2026-01-10", "2026-01-24", "2026-02-05", "2026-02-18", "2026-03-02", "2026-03-19"],
            "city": ["Mumbai", "Delhi", "Mumbai", "Ahmedabad", "Delhi", "Ahmedabad"],
            "plan": ["Basic", "Pro", "Enterprise", "Pro", "Basic", "Enterprise"],
            "renewed": ["No", "Yes", "Yes", "Yes", "No", "Yes"],
            "amount": [1200, 3500, 15000, 3500, 1200, 15000],
        }
    )

    # Part A: DateTime Analytics (Monthly Sales Report)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.strftime("%Y-%m")
    df["is_weekend"] = (df["order_date"].dt.day_of_week >= 5).astype(int)

    monthly_sales = df.groupby("month").agg(
        total_revenue=("amount", "sum"),
        orders=("amount", "count"),
    )
    print("===== Monthly Sales Report =====")
    print(monthly_sales)

    # Part B: ML Feature Encoding
    ml_df = df.drop(columns=["order_date", "month"]).copy()
    ml_df["renewed"] = ml_df["renewed"].map({"Yes": 1, "No": 0})
    ml_df["plan_tier"] = ml_df["plan"].map({"Basic": 0, "Pro": 1, "Enterprise": 2})
    ml_df = ml_df.drop(columns=["plan"])
    ml_df = pd.get_dummies(ml_df, columns=["city"], dtype=int)

    print("\n===== ML-Ready Numeric Features =====")
    print(ml_df)
    print("\nAll numeric dtypes?\n", ml_df.dtypes)


if __name__ == "__main__":
    main()
