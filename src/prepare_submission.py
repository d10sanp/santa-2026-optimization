
import json
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

puzzles = pd.read_csv(ROOT / "data" / "puzzles.csv")
portfolio = pd.read_csv(
    ROOT / "outputs" / "portfolio_submission.csv"
)

# 1. Check columns
assert list(portfolio.columns) == ["id", "program"]

# 2. Check puzzle coverage
assert len(portfolio) == 1000
assert portfolio["id"].is_unique
assert set(portfolio["id"]) == set(puzzles["id"])

# 3. Check every program is valid JSON
total_instructions = 0

for _, row in portfolio.iterrows():
    program = json.loads(row["program"])

    assert isinstance(program, list), row["id"]

    for instruction in program:
        assert isinstance(instruction, list)
        assert len(instruction) == 4

    total_instructions += len(program)

# 4. Save final file in project root
output = ROOT / "submission.csv"

portfolio.to_csv(
    output,
    index=False,
    encoding="utf-8",
    lineterminator="\n"
)

# 5. Read back and verify
check = pd.read_csv(output)

assert list(check.columns) == ["id", "program"]
assert len(check) == 1000
assert check["id"].is_unique

print("=" * 50)
print("FINAL SUBMISSION CREATED")
print("=" * 50)
print("File:", output)
print("Puzzles:", len(check))
print("Instructions:", total_instructions)
print("Average:", total_instructions / len(check))
print("File size:", output.stat().st_size, "bytes")
print("CSV round-trip: PASSED")
print("=" * 50)
