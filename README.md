
# 🎅 Santa 2026 — Kaggle Competition

An optimized arithmetic-program generation solution
for the Kaggle Santa 2026 competition.

The objective is to construct efficient programs that
generate a collection of target integers from a given
set of starting values while respecting register and
value constraints.

## 🏆 Competition Result

| Metric | Result |
|---|---:|
| Competition | Santa 2026 |
| Official Kaggle score | 133,592 |
| Puzzles solved | 1,000 |
| Locally validated puzzles | 1,000 |
| Invalid programs | 0 |
| Submission file | `submission.csv` |

**Best verified instruction count: 133,592**

## 🎯 Project Objective

The objective is to minimize the total number of
instructions required to solve all competition puzzles.

Each puzzle provides:

- Starting integer values.
- Required target values.
- A maximum permitted value.
- A limited number of registers.

The generated arithmetic programs must satisfy all
constraints and produce every required target.

## 🧠 Approach

The solution uses a portfolio-based optimization
strategy.

Instead of relying on a single program generator,
we evaluate multiple candidate solutions for each
puzzle and select the shortest valid program.

### Candidate solutions

1. Independent candidate:
   - Score: 139,256 instructions.
   - All 1,000 puzzles validated.

2. Public-assisted candidate:
   - Score: 133,594 instructions.
   - All 1,000 puzzles validated.

3. Optimized portfolio:
   - Score: 133,592 instructions.
   - All 1,000 puzzles validated.

### Portfolio selection

For each puzzle, we select the candidate with the
lowest instruction count.

This produces a solution that is never worse than
any individual candidate included in the portfolio.

## 📊 Optimization Results

| Version | Total Instructions |
|---|---:|
| Original baseline | 1,490,379 |
| Independent candidate | 139,256 |
| Public-assisted candidate | 133,594 |
| Optimized portfolio | 133,592 |

The portfolio reduces the original baseline by
approximately 91.04%.

## 📁 Project Structure

```text
Santa_2026/
│
├── data/
│   ├── puzzles.csv
│   ├── practice_puzzles.csv
│   └── sample_submission.csv
│
├── src/
│   ├── analyze_families.py
│   ├── benchmark.py
│   ├── analyze_baseline.py
│   ├── compare_candidates.py
│   ├── build_portfolio.py
│   ├── prepare_submission.py
│   └── validator.py
│
├── experiments/
│   ├── baseline_report.csv
│   ├── candidate_comparison.csv
│   ├── portfolio_comparison.csv
│   └── portfolio_report.csv
│
├── outputs/
│   └── portfolio_submission.csv
│
├── submission.csv
├── .gitignore
└── README.md
```

## ⚙️ Environment

- Language: Python
- Editor: Visual Studio Code
- Operating System: Windows
- Compute: Local CPU
- Data processing: Pandas
- Serialization: JSON

## 🚀 Running the Project

Install dependencies:

```bash
pip install pandas numpy
```

Analyze practice puzzles:

```bash
python src/analyze_families.py
```

Run the original benchmark:

```bash
python src/benchmark.py
```

Analyze baseline performance:

```bash
python src/analyze_baseline.py
```

Compare candidate solutions:

```bash
python src/compare_candidates.py
```

Build the optimized portfolio:

```bash
python src/build_portfolio.py
```

Prepare the final submission:

```bash
python src/prepare_submission.py
```

## ✅ Validation

Every selected program is independently validated
against its corresponding puzzle.

Validation checks include:

- Correct arithmetic operations.
- Register constraints.
- Maximum value constraints.
- Target coverage.
- Program validity.

All 1,000 programs passed local independent
validation before submission.

## 🔬 Future Improvements

Potential research directions:

- Common-subexpression elimination.
- Shared intermediate-value optimization.
- Arithmetic expression dictionaries.
- Backward target decomposition.
- Register allocation and scheduling.
- Search-based program compression.
- Puzzle-specific optimization strategies.

The goal is to reduce the total instruction count
while preserving correctness across every puzzle.

## 📜 Credits and References

Competition:
https://www.kaggle.com/competitions/santa-2026

Research repository:
https://github.com/Hansen0223/Santa_2026

This project uses publicly available research as
reference material. Refer to the original sources
for their licenses and attribution requirements.

## 👨‍💻 Development

Built and experimented with locally using Python
and Visual Studio Code.

**Current best official submission score: 133,592.**