
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_csv(ROOT / "data" / "puzzles.csv")

print("Total puzzles:", len(df))
print("\nColumns:", df.columns.tolist())

# Inspect the distribution of starting values
starting_counts = []
target_counts = []

for _, row in df.iterrows():
    starting = json.loads(row["starting_values"])
    targets = json.loads(row["targets"])

    starting_counts.append(len(starting))
    target_counts.append(len(targets))

print("\nStarting values statistics")
print(pd.Series(starting_counts).describe())

print("\nTarget counts statistics")
print(pd.Series(target_counts).describe())

print("\nExample puzzles")

for i in range(min(5, len(df))):
    row = df.iloc[i]

    print(f"\nPuzzle {row['id']}")
    print("Starting:", row["starting_values"])
    print("Targets:", row["targets"])
