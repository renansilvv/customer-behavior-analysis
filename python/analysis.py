import math
import pandas as pd

fact_sales = pd.read_csv("data/fact_sales.csv")
customer_summary = pd.read_csv("data/customer_summary.csv")
monthly_sales = pd.read_csv("data/monthly_sales.csv")
customer_revenue_rank = pd.read_csv("data/customer_revenue_rank.csv")
repeat_rate = pd.read_csv("data/repeat_rate.csv")

print("Fact sales:")
print(fact_sales.head(), "\n")

print("Customer summary:")
print(customer_summary.head(), "\n")

print("Monthly sales:")
print(monthly_sales.head(), "\n")

print("Top 10 customers by revenue:")
print(customer_revenue_rank.head(10), "\n")

print("Repeat rate:")
print(repeat_rate, "\n")

print("General summary:")
print(f"Total sales rows: {len(fact_sales)}")
print(f"Total customers: {customer_summary['customer_unique_id'].nunique()}")
print(f"Total revenue: {fact_sales['revenue'].sum():.2f}")
print(f"Average revenue per customer: {customer_summary['total_revenue'].mean():.2f}")

# Verify the grain and key fields of the analytical layer.
print("\nData quality checks:")
checks = {
    "Non-null order and customer identifiers": not fact_sales[["order_id", "customer_unique_id", "order_item_id"]].isna().any().any(),
    "Unique order items": not fact_sales.duplicated(["order_id", "order_item_id"]).any(),
    "Unique customer summaries": not customer_summary["customer_unique_id"].duplicated().any(),
    "Consistent customer counts": customer_summary["customer_unique_id"].nunique() == fact_sales["customer_unique_id"].nunique(),
    "Consistent customer order totals": customer_summary["total_orders"].sum() == fact_sales["order_id"].nunique(),
    "Consistent revenue totals": math.isclose(customer_summary["total_revenue"].sum(), fact_sales["revenue"].sum(), abs_tol=0.01),
}
if len(customer_summary) and len(repeat_rate) == 1:
    computed_repeat_rate = (customer_summary["total_orders"] > 1).mean()
    checks["Consistent repeat rate"] = math.isclose(
        computed_repeat_rate, float(repeat_rate["repeat_rate"].iloc[0]), abs_tol=0.0001
    )
else:
    checks["Consistent repeat rate"] = False

for label, passed in checks.items():
    print(f"{'OK' if passed else 'FAIL'}: {label}")

print(f"Distinct delivered orders: {fact_sales['order_id'].nunique():,}")
if not all(checks.values()):
    raise SystemExit("Data quality checks failed; review the exported views.")
