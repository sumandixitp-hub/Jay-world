"""
Small Business Sales Analysis
Beginner-friendly Python project using pandas and matplotlib.

The included CSV contains fictional sample data for learning purposes.
Run: python sales_analysis.py
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path(__file__).with_name("sample_sales_data.csv")
OUTPUT_DIR = Path(__file__).with_name("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA_FILE, parse_dates=["Date"])

    # Calculate business performance measures.
    df["Revenue_INR"] = df["Units_Sold"] * df["Selling_Price_per_Unit_INR"]
    df["Cost_INR"] = df["Units_Sold"] * df["Cost_per_Unit_INR"]
    df["Profit_INR"] = df["Revenue_INR"] - df["Cost_INR"]

    total_revenue = df["Revenue_INR"].sum()
    total_cost = df["Cost_INR"].sum()
    total_profit = df["Profit_INR"].sum()
    units_sold = df["Units_Sold"].sum()
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

    monthly = df.groupby(df["Date"].dt.to_period("M")).agg(
        Revenue=("Revenue_INR", "sum"),
        Profit=("Profit_INR", "sum"),
        Units=("Units_Sold", "sum")
    )
    monthly.index = monthly.index.astype(str)

    product_summary = df.groupby("Product").agg(
        Units_Sold=("Units_Sold", "sum"),
        Revenue=("Revenue_INR", "sum"),
        Profit=("Profit_INR", "sum")
    ).sort_values("Revenue", ascending=False)

    category_summary = df.groupby("Category").agg(
        Revenue=("Revenue_INR", "sum"),
        Profit=("Profit_INR", "sum")
    ).sort_values("Profit", ascending=False)

    best_product = product_summary["Revenue"].idxmax()
    best_month = monthly["Revenue"].idxmax()

    print("\nSMALL BUSINESS SALES REPORT")
    print("=" * 32)
    print(f"Total revenue:       Rs. {total_revenue:,.0f}")
    print(f"Total costs:         Rs. {total_cost:,.0f}")
    print(f"Total profit:        Rs. {total_profit:,.0f}")
    print(f"Units sold:          {units_sold:,.0f}")
    print(f"Profit margin:       {profit_margin:.1f}%")
    print(f"Top product by sales: {best_product}")
    print(f"Best month by sales:  {best_month}")
    print("\nPRODUCT PERFORMANCE")
    print(product_summary.to_string())
    print("\nCATEGORY PERFORMANCE")
    print(category_summary.to_string())

    # Save summary tables for the portfolio.
    monthly.to_csv(OUTPUT_DIR / "monthly_summary.csv")
    product_summary.to_csv(OUTPUT_DIR / "product_summary.csv")
    category_summary.to_csv(OUTPUT_DIR / "category_summary.csv")

    # Chart 1: monthly revenue and profit.
    ax = monthly[["Revenue", "Profit"]].plot(kind="bar", figsize=(10, 5))
    ax.set_title("Monthly Revenue and Profit")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (INR)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_revenue_profit.png", dpi=160)
    plt.close()

    # Chart 2: revenue by product.
    ax = product_summary["Revenue"].sort_values().plot(kind="barh", figsize=(8, 5))
    ax.set_title("Revenue by Product")
    ax.set_xlabel("Revenue (INR)")
    ax.set_ylabel("Product")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "revenue_by_product.png", dpi=160)
    plt.close()

    print(f"\nFiles saved in: {OUTPUT_DIR}")
    print("Note: This is an educational project using fictional sample data.")

if __name__ == "__main__":
    main()
