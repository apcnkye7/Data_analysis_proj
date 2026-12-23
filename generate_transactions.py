import numpy as np
import pandas as pd

ROW_COUNT = 240
SEED = 42

rng = np.random.default_rng(seed=SEED)
unit_prices = rng.uniform(20, 500, size=ROW_COUNT).round(2)
unit_costs = (unit_prices * rng.uniform(0.45, 0.80, size=ROW_COUNT)).round(2)

transactions = pd.DataFrame(
    {
        "transaction_id": [f"TX-{number:04d}" for number in range(1, ROW_COUNT + 1)],
        "region": rng.choice(["North", "South", "East", "West"], size=ROW_COUNT),
        "category": rng.choice(
            ["Electronics", "Home", "Office", "Sports"], size=ROW_COUNT
        ),
        "channel": rng.choice(
            ["Online", "Store", "Partner"],
            size=ROW_COUNT,
            p=[0.45, 0.40, 0.15],
        ),
        "units": rng.integers(1, 12, size=ROW_COUNT),
        "unit_price": unit_prices,
        "unit_cost": unit_costs,
        "discount_rate": rng.choice(
            [0.00, 0.05, 0.10, 0.15, 0.25],
            size=ROW_COUNT,
            p=[0.20, 0.25, 0.30, 0.20, 0.05],
        ),
    }
)
transactions.loc[5, "region"] = None
transactions.loc[12, "units"] = -3
transactions.loc[30] = transactions.loc[29]
transactions.loc[45, "category"] = "electronics"
transactions.loc[60, "discount_rate"] = 0.90
transactions.loc[90, "units"] = 200
transactions.loc[90, "discount_rate"] = 0.25
transactions.loc[90, "unit_cost"] = round(
    transactions.loc[90, "unit_price"] * 0.95, 2
)

transactions.to_csv("transactions_raw.csv", index=False)
print(
    "Created transactions_raw.csv with "
    f"{len(transactions)} rows and intentional data-quality defects."
)