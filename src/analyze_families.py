
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_csv(ROOT / "data" / "practice_puzzles.csv")

df["starting_count"] = df["starting_values"].apply(
    lambda x: len(json.loads(x))
)

df["target_count"] = df["targets"].apply(
    lambda x: len(json.loads(x))
)

df["max_target"] = df["targets"].apply(
    lambda x: max(json.loads(x))
)

print("\nFAMILY DISTRIBUTION")
print(df["family"].value_counts())

print("\nFAMILY STATISTICS")

stats = df.groupby("family").agg(
    puzzles=("id", "count"),
    avg_starting_values=("starting_count", "mean"),
    avg_targets=("target_count", "mean"),
    avg_lower_bound=("lower_bound", "mean"),
    avg_value_limit=("value_limit", "mean"),
)

print(stats.to_string())

print("\nDESIGN TIER DISTRIBUTION")
print(pd.crosstab(df["family"], df["design_tier"]))

print("\nSAMPLE PUZZLES BY FAMILY")

for family, group in df.groupby("family"):
    row = group.iloc[0]

    print("\nFamily:", family)
    print("Starting:", row["starting_values"])
    print("Targets:", row["targets"])
    print("Lower bound:", row["lower_bound"])
