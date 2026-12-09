
import json
from pathlib import Path

import pandas as pd

from validator import validate_program

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

puzzles = pd.read_csv(DATA / "puzzles.csv")
baseline = pd.read_csv(
    ROOT / "experiments" / "baseline_report.csv"
)

puzzle_lookup = {
    row["id"]: {
        "starting_values": json.loads(row["starting_values"]),
        "targets": json.loads(row["targets"]),
        "value_limit": int(row["value_limit"]),
        "registers": int(row["registers"]),
    }
    for _, row in puzzles.iterrows()
}

baseline_lookup = dict(
    zip(baseline["id"], baseline["instructions"])
)

candidate_files = {
    "independent":  "submission.csv",
    "public_assisted":  "submission(1).csv",
}

all_results = []

for name, path in candidate_files.items():

    if not (ROOT / path).exists():
        print(f"\nMissing candidate: {path}")
        continue

    print(f"\nEvaluating {name}...")

    candidate = pd.read_csv(ROOT / path)

    assert candidate.columns.tolist() == ["id", "program"]
    assert candidate["id"].is_unique
    assert set(candidate["id"]) == set(puzzle_lookup)

    score = 0
    invalid = 0
    wins = 0
    losses = 0
    ties = 0

    for _, row in candidate.iterrows():

        puzzle_id = row["id"]
        program = json.loads(row["program"])

        result = validate_program(
            puzzle_lookup[puzzle_id],
            program
        )

        if not result["valid"]:
            invalid += 1
            print(
                "INVALID:",
                puzzle_id,
                result["error"],
                result["missing_targets"][:5]
            )
            continue

        steps = result["instructions"]
        score += steps

        old_steps = baseline_lookup[puzzle_id]

        if steps < old_steps:
            wins += 1
        elif steps > old_steps:
            losses += 1
        else:
            ties += 1

        all_results.append({
            "id": puzzle_id,
            "candidate": name,
            "valid": True,
            "instructions": steps,
            "baseline_instructions": old_steps,
            "improvement": old_steps - steps,
        })

    print("\nRESULT:", name)
    print("Score:", score)
    print("Invalid:", invalid)
    print("Better puzzles:", wins)
    print("Worse puzzles:", losses)
    print("Tied puzzles:", ties)

    if invalid == 0:
        print("VALID COMPLETE CANDIDATE!")
        print("Improvement:", 1490379 - score)

if all_results:
    pd.DataFrame(all_results).to_csv(
        ROOT / "experiments" / "candidate_comparison.csv",
        index=False
    )

print("\nComparison finished.")