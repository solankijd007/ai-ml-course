"""AI/ML Course - Day 18 Mini Project 18: Sales & Customer Insights Engine.

Combines pd.merge() (SQL JOIN), multi-condition filtering,
groupby().agg() (SQL GROUP BY), and sorting to answer real business questions.
"""

import pandas as pd


def main() -> None:
    customers = pd.DataFrame(
        {
            "customer_id": ["C1", "C2", "C3", "C4"],
            "name": ["Aarav", "Priya", "Rohan", "Neha"],
            "city": ["Mumbai", "Ahmedabad", "Mumbai", "Delhi"],
            "segment": ["Enterprise", "SMB", "Enterprise", "Startup"],
        }
    )

    orders = pd.DataFrame(
        {
            "order_id": [101, 102, 103, 104, 105, 106],
            "customer_id": ["C1", "C2", "C1", "C3", "C4", "C2"],
            "category": ["AI API", "Cloud", "AI API", "Cloud", "AI API", "AI API"],
            "amount": [15000, 8000, 22000, 12000, 5000, 9500],
        }
    )

    # 1. Merge orders with customers (LEFT JOIN)
    merged = pd.merge(orders, customers, on="customer_id", how="left")
    print("===== Merged Orders + Customers =====")
    print(merged)

    # 2. Revenue by City
    city_rev = (
        merged.groupby("city")
        .agg(total_revenue=("amount", "sum"), orders=("order_id", "count"), avg_order=("amount", "mean"))
        .sort_values("total_revenue", ascending=False)
    )
    print("\n===== Revenue by City =====")
    print(city_rev.round(2))

    # 3. High-value AI API orders (> 10,000)
    high_ai = merged[(merged["category"] == "AI API") & (merged["amount"] > 10000)].sort_values(
        "amount", ascending=False
    )
    print("\n===== High-Value AI API Orders (>10k) =====")
    print(high_ai[["order_id", "name", "city", "amount"]])

    # 4. Top Customer by Total Spend
    top_customers = merged.groupby("name")["amount"].sum().sort_values(ascending=False)
    print("\n===== Customer Spend Leaderboard =====")
    print(top_customers)


if __name__ == "__main__":
    main()
