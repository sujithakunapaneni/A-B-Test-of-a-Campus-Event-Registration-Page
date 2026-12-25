#!/usr/bin/env python3
"""
Registration form A/B comparison using synthetic, independent groups.

ANALYSIS PLAN (defined before calculating results)
1. Include eligible visitors in Version A and Version B.
2. Treat completion as a binary outcome: 1 = completed, 0 = not completed.
3. Calculate each group's completion rate.
4. Report absolute improvement as B rate minus A rate (percentage points).
5. Report relative improvement as (B rate - A rate) / A rate * 100.
6. Use a two-sided, pooled two-proportion z-test at alpha = 0.05.
7. Interpret the p-value as evidence about a difference, not proof of causation.
No real visitor tracking or personal information is used.
"""

import csv
import math
from collections import defaultdict
from pathlib import Path

DATA_FILE = Path(__file__).with_name("experiment.csv")
OUTPUT_FILE = Path(__file__).with_name("outputs") / "analysis_output.txt"
ALPHA = 0.05

def two_proportion_z_test(success_a, n_a, success_b, n_b):
    """Return z statistic and two-sided p-value for pooled two-proportion test."""
    p_a = success_a / n_a
    p_b = success_b / n_b
    pooled = (success_a + success_b) / (n_a + n_b)
    standard_error = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    if standard_error == 0:
        return 0.0, 1.0
    z = (p_b - p_a) / standard_error
    # Two-sided standard normal tail probability, using Python standard library.
    p_value = math.erfc(abs(z) / math.sqrt(2))
    return z, p_value

def main():
    groups = defaultdict(list)
    seen_ids = set()

    with DATA_FILE.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        required = {"visitor_id", "form_version", "eligible", "completed"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"CSV must contain columns: {sorted(required)}")

        for row in reader:
            visitor_id = row["visitor_id"].strip()
            if not visitor_id or visitor_id in seen_ids:
                raise ValueError(f"Missing or duplicate visitor_id: {visitor_id!r}")
            seen_ids.add(visitor_id)

            version = row["form_version"].strip()
            eligible = int(row["eligible"])
            completed = int(row["completed"])
            if version not in {"A", "B"}:
                raise ValueError(f"Unexpected form_version: {version}")
            if eligible not in {0, 1} or completed not in {0, 1}:
                raise ValueError("eligible and completed must be 0 or 1")
            if completed == 1 and eligible == 0:
                raise ValueError("A non-eligible visitor cannot be marked completed")
            if eligible == 1:
                groups[version].append(completed)

    if not groups["A"] or not groups["B"]:
        raise ValueError("Both A and B must contain eligible visitors.")
    n_a, n_b = len(groups["A"]), len(groups["B"])
    if n_a < 100 or n_b < 100:
        raise ValueError(f"At least 100 eligible visitors per group required; got A={n_a}, B={n_b}")

    success_a, success_b = sum(groups["A"]), sum(groups["B"])
    rate_a, rate_b = success_a / n_a, success_b / n_b
    absolute = rate_b - rate_a
    relative = (absolute / rate_a * 100) if rate_a else float("inf")
    z, p_value = two_proportion_z_test(success_a, n_a, success_b, n_b)

    conclusion = (
        "Statistically significant difference at the 5% level."
        if p_value < ALPHA else
        "No statistically significant difference at the 5% level."
    )
    winner = "B" if rate_b > rate_a else ("A" if rate_a > rate_b else "Tie")

    lines = [
        "REGISTRATION FORM A/B EXPERIMENT — ANALYSIS OUTPUT",
        "Dataset: experiment.csv (synthetic independent groups)",
        "",
        f"Version A: {success_a}/{n_a} completions = {rate_a * 100:.2f}%",
        f"Version B: {success_b}/{n_b} completions = {rate_b * 100:.2f}%",
        f"Absolute improvement (B - A): {absolute * 100:.2f} percentage points",
        f"Relative improvement vs A: {relative:.2f}%",
        f"Two-proportion z statistic: {z:.4f}",
        f"Two-sided p-value: {p_value:.6f}",
        f"Significance threshold (alpha): {ALPHA}",
        f"Statistical interpretation: {conclusion}",
        f"Higher observed completion rate: Version {winner}",
        "",
        "Caution: Synthetic data demonstrates the analysis workflow only.",
        "A statistically significant result does not establish causation or guarantee",
        "that the same effect will occur with real visitors.",
    ]
    output = "\n".join(lines) + "\n"
    print(output, end="")
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(output, encoding="utf-8")

if __name__ == "__main__":
    main()
