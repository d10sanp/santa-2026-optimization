
import json
from pathlib import Path

import pandas as pd

from validator import validate_program

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
EXTERNAL = ROOT / "external" / "Santa_2026"
OUTPUT = ROOT / "outputs"

OUTPUT.mkdir(exist_ok=True)

puzzles = pd.read_csv(DATA / "puzzles.csv")

candidates = {
    "sample": pd.read_csv(DATA / "sample_submission.csv"),
    "independent": pd.read_csv("submission.csv"),
    "public_assisted": pd.read_csv( "submission(1).csv"
    ),
}

puzzle_lookup = {
    row["id"]: {
        "starting_values": json.loads(row["starting_values"]),
        "targets": json.loads(row["targets"]),
        "value_limit": int(row["value_limit"]),
        "registers": int(row["registers"]),
    }
    for _, row in puzzles.iterrows()
}

# Check candidate coverage
expected_ids = set(puzzle_lookup)

for name, df in candidates.items():
    assert df["id"].is_unique, f"Duplicate IDs in {name}"
    assert set(df["id"]) == expected_ids, (
        f"Puzzle coverage mismatch in {name}"
    )

best_programs = {}
best_sources = {}
best_scores = {}

source_wins = {
    name: 0 for name in candidates
}

comparison_rows = []

for puzzle_id, puzzle in puzzle_lookup.items():

    best_score = float("inf")
    best_program = None
    best_source = None

    for source, df in candidates.items():

        row = df.loc[df["id"] == puzzle_id].iloc[0]
        program = json.loads(row["program"])

        result = validate_program(puzzle, program)

        if not result["valid"]:
            raise RuntimeError(
                f"Invalid program: {source}, {puzzle_id}, {result}"
            )

        score = result["instructions"]

        comparison_rows.append({
            "id": puzzle_id,
            "source": source,
            "instructions": score,
        })

        if score < best_score:
            best_score = score
            best_program = program
            best_source = source

    best_programs[puzzle_id] = best_program
    best_sources[puzzle_id] = best_source
    best_scores[puzzle_id] = best_score

    source_wins[best_source] += 1

# Create final portfolio
portfolio = pd.DataFrame([
    {
        "id": puzzle_id,
        "program": json.dumps(best_programs[puzzle_id])
    }
    for puzzle_id in puzzle_lookup
])

portfolio_path = OUTPUT / "portfolio_submission.csv"
portfolio.to_csv(portfolio_path, index=False)

# Save detailed reports
comparison = pd.DataFrame(comparison_rows)

comparison.to_csv(
    ROOT / "experiments" / "portfolio_comparison.csv",
    index=False
)

pd.DataFrame([
    {
        "id": puzzle_id,
        "instructions": best_scores[puzzle_id],
        "source": best_sources[puzzle_id],
    }
    for puzzle_id in puzzle_lookup
]).to_csv(
    ROOT / "experiments" / "portfolio_report.csv",
    index=False
)

print("\nPORTFOLIO RESULTS")
print("=" * 45)

print("Total score:", sum(best_scores.values()))
print("Average:", sum(best_scores.values()) / len(best_scores))
print("\nSource selected per puzzle:")

for source, count in source_wins.items():
    print(f"{source}: {count}")

print("\nSaved:", portfolio_path)
print("All programs independently validated.")
