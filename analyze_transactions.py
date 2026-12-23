import numpy as np
import pandas as pd

raw = pd.read_csv("transactions_raw.csv")
raw["naive_revenue"] = (
    raw["units"] * raw["unit_price"] * (1 - raw["discount_rate"])
)
naive_total = raw["naive_revenue"].sum()

quality_counts = {
    "missing_region": int(raw["region"].isna().sum()),
    "duplicate_transaction_id_rows": int(
        raw["transaction_id"].duplicated(keep=False).sum()
    ),
    "nonpositive_units": int((raw["units"] <= 0).sum()),
    "discount_outside_0_to_0_60": int(
        ((raw["discount_rate"] < 0) | (raw["discount_rate"] > 0.60)).sum()
    ),
    "inconsistent_category_case": int((raw["category"] == "electronics").sum()),
}

quality_report = pd.DataFrame(
    {
        "issue": list(quality_counts.keys()),
        "affected_rows": list(quality_counts.values()),
    }
)

quality_report.to_csv("data_quality_report.csv", index=False)

print(f"Naive revenue before validation: ${naive_total:,.2f}")
print("Data-quality issues:")
for issue, affected_rows in quality_counts.items():
    print(f"  {issue}: {affected_rows}")


clean = raw.copy()
clean["region"] = clean["region"].fillna("Unknown")
clean.loc[clean["category"] == "electronics", "category"] = "Electronics"
clean = clean.drop_duplicates(subset=["transaction_id"], keep="first")
clean = clean.loc[clean["units"] > 0].copy()
clean = clean.loc[
    (clean["discount_rate"] >= 0) & (clean["discount_rate"] <= 0.60)
].copy()

clean["gross_revenue"] = clean["units"] * clean["unit_price"]
clean["net_revenue"] = clean["gross_revenue"] * (1 - clean["discount_rate"])
clean["profit"] = clean["net_revenue"] - clean["units"] * clean["unit_cost"]
clean["margin_pct"] = np.where(
    clean["net_revenue"] > 0,
    clean["profit"] / clean["net_revenue"] * 100,
    0,
)

clean_total = clean["net_revenue"].sum()
revenue_adjustment = naive_total - clean_total
clean.to_csv("transactions_clean.csv", index=False)

print(f"Validated net revenue: ${clean_total:,.2f}")
print(f"Revenue adjustment after cleaning: ${revenue_adjustment:,.2f}")

large_order_threshold = np.percentile(clean["net_revenue"], 95)
clean["is_large_order"] = clean["net_revenue"] >= large_order_threshold
clean.to_csv("transactions_clean.csv", index=False)

large_orders = clean.loc[
    clean["is_large_order"],
    [
        "transaction_id",
        "region",
        "category",
        "channel",
        "net_revenue",
        "profit",
        "margin_pct",
    ],
]
large_orders.to_csv("large_orders.csv", index=False)
segment_performance = (
    clean.groupby(["region", "category", "channel"], as_index=False)[
        ["units", "net_revenue", "profit"]
    ]
    .sum()
    .sort_values(by="profit", ascending=False, ignore_index=True)
)
segment_performance["margin_pct"] = np.where(
    segment_performance["net_revenue"] > 0,
    segment_performance["profit"] / segment_performance["net_revenue"] * 100,
    0,
)
segment_performance.to_csv("segment_performance.csv", index=False)

top_segment = segment_performance.loc[0]
summary_lines = [
    "Retail Revenue Integrity Audit",
    f"Raw naive revenue: ${naive_total:,.2f}",
    f"Validated net revenue: ${clean_total:,.2f}",
    f"Revenue adjustment: ${revenue_adjustment:,.2f}",
    f"Clean transaction count: {len(clean)}",
    f"95th-percentile large-order threshold: ${large_order_threshold:,.2f}",
    f"Large orders flagged: {int(clean['is_large_order'].sum())}",
    (
        "Top segment by profit: "
        f"{top_segment['region']} / {top_segment['category']} / "
        f"{top_segment['channel']} (${top_segment['profit']:,.2f})"
    ),
]
summary_text = "\n".join(summary_lines)

with open("executive_summary.txt", "w", encoding="utf-8") as summary_file:
    summary_file.write(summary_text + "\n")

print(f"95th-percentile threshold: ${large_order_threshold:,.2f}")
print(summary_lines[-1])
print("Exported the cleaned data and final report pack.")