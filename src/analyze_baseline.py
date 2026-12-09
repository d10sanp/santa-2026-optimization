
import pandas as pd
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

puzzles = pd.read_csv(DATA / "puzzles.csv")
baseline = pd.read_csv(
    ROOT / "experiments" / "baseline_report.csv"
)

df = puzzles.merge(baseline, on="id")

df["starting_count"] = df["starting_values"].apply(
    lambda x: len(json.loads(x))
)

df["target_count"] = df["targets"].apply(
    lambda x: len(json.loads(x))
)

df["targets_already_available"] = df.apply(
    lambda row: len(
        set(json.loads(row["targets"]))
        & set(json.loads(row["starting_values"]))
    ),
    axis=1
)

df["minimum_new_values"] = (
    df["target_count"] - df["targets_already_available"]
)

df["extra_instructions"] = (
    df["instructions"] - df["minimum_new_values"]
)

print("=" * 65)
print("BASELINE ANALYSIS")
print("=" * 65)

print("Total score:", df["instructions"].sum())
print("Average instructions:", df["instructions"].mean())
print("Median instructions:", df["instructions"].median())
print("Minimum:", df["instructions"].min())
print("Maximum:", df["instructions"].max())

print("\nTOP 20 MOST EXPENSIVE PUZZLES")

columns = [
    "id",
    "starting_count",
    "target_count",
    "instructions",
    "minimum_new_values",
    "extra_instructions",
]

print(
    df.sort_values("instructions", ascending=False)
      [columns]
      .head(20)
      .to_string(index=False)
)

print("\nTOP 20 MOST EXPENSIVE RELATIVE TO LOWER BOUND")

print(
    df.sort_values("extra_instructions", ascending=False)
      [columns]
      .head(20)
      .to_string(index=False)
)

df.to_csv(
    ROOT / "experiments" / "puzzle_analysis.csv",
    index=False
)

print("\nSaved puzzle_analysis.csv")