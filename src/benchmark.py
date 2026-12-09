
import json
from pathlib import Path

import pandas as pd

from validator import validate_program

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

puzzles = pd.read_csv(DATA / "puzzles.csv")
submission = pd.read_csv(DATA / "sample_submission.csv")

print("Submission columns:", submission.columns.tolist())
print("Submission shape:", submission.shape)

assert submission.columns.tolist() == ["id", "program"]

puzzle_lookup = {
    row["id"]: row
    for _, row in puzzles.iterrows()
}

assert set(submission["id"]) == set(puzzles["id"])
assert submission["id"].is_unique

results = []
total_score = 0
invalid = 0

for _, row in submission.iterrows():

    puzzle = puzzle_lookup[row["id"]]

    puzzle_data = {
        "starting_values": json.loads(
            puzzle["starting_values"]
        ),
        "targets": json.loads(
            puzzle["targets"]
        ),
        "value_limit": int(puzzle["value_limit"]),
        "registers": int(puzzle["registers"]),
    }

    program = json.loads(row["program"])

    report = validate_program(puzzle_data, program)

    if not report["valid"]:
        invalid += 1
        print(
            "INVALID:",
            row["id"],
            report["error"],
            "Missing:",
            report["missing_targets"][:5],
        )

    total_score += report["instructions"]

    results.append({
        "id": row["id"],
        "valid": report["valid"],
        "instructions": report["instructions"],
        "error": report["error"],
    })

results_df = pd.DataFrame(results)

print("\n" + "=" * 50)
print("BASELINE RESULTS")
print("=" * 50)

print("Total puzzles:", len(results_df))
print("Valid puzzles:", results_df["valid"].sum())
print("Invalid puzzles:", invalid)
print("Total instructions:", total_score)

if invalid == 0:
    print("Baseline independently validated!")
else:
    print("WARNING: Do not use this baseline as a trusted solution.")

results_df.to_csv(
    ROOT / "experiments" / "baseline_report.csv",
    index=False
)
