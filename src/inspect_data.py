
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

files = [
    "puzzles.csv",
    "practice_puzzles.csv",
    "sample_submission.csv",
]

# 1. Verify files exist
for filename in files:
    path = DATA / filename
    assert path.exists(), f"Missing file: {path}"
    print(f"Found: {filename} ({path.stat().st_size:,} bytes)")

# 2. Load datasets
puzzles = pd.read_csv(DATA / "puzzles.csv")
practice = pd.read_csv(DATA / "practice_puzzles.csv")
submission = pd.read_csv(DATA / "sample_submission.csv")

# 3. Inspect schemas
for name, df in [
    ("PUZZLES", puzzles),
    ("PRACTICE", practice),
    ("SUBMISSION", submission),
]:
    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nData types:")
    print(df.dtypes)
    print("\nFirst 3 rows:")
    print(df.head(3).to_string(index=False))

# 4. Inspect one complete puzzle
print("\nFIRST PUZZLE AS DICTIONARY")
print(puzzles.iloc[0].to_dict())

# 5. Inspect the first submission row
print("\nFIRST SUBMISSION AS DICTIONARY")
print(submission.iloc[0].to_dict())

# 6. Save a complete schema report
report = {
    "puzzles_shape": puzzles.shape,
    "puzzles_columns": puzzles.columns.tolist(),
    "practice_shape": practice.shape,
    "practice_columns": practice.columns.tolist(),
    "submission_shape": submission.shape,
    "submission_columns": submission.columns.tolist(),
}

(ROOT / "experiments").mkdir(exist_ok=True)

with open(ROOT / "experiments" / "schema.json", "w") as f:
    json.dump(report, f, indent=2, default=str)

print("\nInspection complete!")