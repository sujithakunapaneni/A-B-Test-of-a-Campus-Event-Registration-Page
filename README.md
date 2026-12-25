# Registration Form A/B Comparison

A small Python project for comparing two fictional registration form versions using independent groups.

## Files
- `experiment.csv` — synthetic visitor-level data (200 eligible visitors per version).
- `analysis.py` — validates the data, calculates completion rates and improvements, and runs a two-sided two-proportion z-test.
- `report.md` — experiment design, pre-defined analysis plan, results, interpretation, and limitations.
- `outputs/analysis_output.txt` — saved output from running the analysis.
- `outputs/verification.log` — checks performed on the project and dataset.

## Requirements
- Python 3.8 or later
- No third-party packages required (Python standard library only)

## Run
From this project folder, run:

```bash
python analysis.py
```

The script reads `experiment.csv`, prints the results, and refreshes `outputs/analysis_output.txt`.

## Experiment definition
- Version A and Version B are independent groups.
- Each group has at least 100 eligible visitors.
- Completion event: a successful registration submission (`completed = 1`).
- The data is synthetic and does not track real visitors.

## Key observations
See `report.md` and `outputs/analysis_output.txt` for the calculated completion rates, absolute improvement in percentage points, relative improvement, z statistic, and p-value.

## Limitations
The data is fictional and intended only to demonstrate the assignment workflow. Statistical significance is not proof of causation, and the result must not be generalized to real visitors.
