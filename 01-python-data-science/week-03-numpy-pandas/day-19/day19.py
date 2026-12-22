"""AI/ML Course - Day 19 Mini Project 19: Automated EDA & Outlier Inspector.

Runs statistical profiling, IQR outlier detection, correlation analysis,
and pivot summary on a simulated SaaS customer dataset.
"""

import pandas as pd


def detect_outliers_iqr(series: pd.Series) -> tuple[float, float, pd.Series]:
    """Return lower bound, upper bound, and outlier values using the 1.5*IQR rule."""
    q1 = float(series.quantile(0.25))
    q3 = float(series.quantile(0.75))
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = series[(series < lower) | (series > upper)]
    return lower, upper, outliers


def main() -> None:
    df = pd.DataFrame(
        {
            "city": ["Mumbai", "Mumbai", "Delhi", "Ahmedabad", "Delhi", "Ahmedabad", "Mumbai", "Delhi"],
            "plan": ["Pro", "Basic", "Pro", "Pro", "Basic", "Basic", "Enterprise", "Pro"],
            "tenure_months": [12, 3, 18, 10, 4, 6, 36, 15],
            "api_calls_k": [120, 25, 190, 95, 30, 45, 950, 160],
            "monthly_bill": [2400, 600, 3600, 1900, 700, 950, 28000, 3100],
        }
    )

    print("===== 1. Central Tendency & Spread =====")
    for col in ["tenure_months", "api_calls_k", "monthly_bill"]:
        print(
            f"{col:<14} | Mean: {df[col].mean():>8.2f} | Median: {df[col].median():>8.2f} | Std: {df[col].std():>8.2f}"
        )

    print("\n===== 2. IQR Outlier Check (monthly_bill) =====")
    low, high, outliers = detect_outliers_iqr(df["monthly_bill"])
    print(f"Normal Range: [{low:.2f}, {high:.2f}]")
    print("Outliers detected:\n", df.loc[outliers.index, ["city", "plan", "monthly_bill"]])

    print("\n===== 3. Correlation Matrix =====")
    print(df.corr(numeric_only=True).round(3))

    print("\n===== 4. Pivot Table (Avg Monthly Bill by City x Plan) =====")
    pivot = pd.pivot_table(
        df, values="monthly_bill", index="city", columns="plan", aggfunc="mean", fill_value=0
    )
    print(pivot.round(2))


if __name__ == "__main__":
    main()
