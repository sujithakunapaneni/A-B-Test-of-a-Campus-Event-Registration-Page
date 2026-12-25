# Registration Form A/B Comparison Report

## 1. Objective
Compare the completion rates of two fictional registration form versions, A and B, using independent groups of eligible visitors.

## 2. Data and experiment design
- **Dataset:** `experiment.csv`
- **Data type:** Fully synthetic; no real visitor tracking or personal information.
- **Version A:** 200 eligible fictional visitors.
- **Version B:** 200 eligible fictional visitors.
- **Completion event:** `completed = 1` means the eligible visitor successfully submitted the registration form; `completed = 0` means they did not.
- **Groups:** Independent groups. Each fictional visitor belongs to only one version.

The CSV contains one row per fictional visitor, with a unique visitor ID, assigned form version, eligibility flag, and completion outcome.

## 3. Analysis plan (specified before calculating results)
1. Include only rows where `eligible = 1`.
2. Calculate completion rate = completions / eligible visitors for each version.
3. Calculate absolute improvement as Version B rate minus Version A rate, expressed in percentage points.
4. Calculate relative improvement as (Version B rate minus Version A rate) divided by Version A rate, multiplied by 100.
5. Test the difference with a two-sided pooled two-proportion z-test at a 5% significance level (alpha = 0.05).
6. Use the p-value as statistical evidence of a difference; do not treat it as proof of causation.

## 4. Results

```text
REGISTRATION FORM A/B EXPERIMENT — ANALYSIS OUTPUT
Dataset: experiment.csv (synthetic independent groups)

Version A: 100/200 completions = 50.00%
Version B: 126/200 completions = 63.00%
Absolute improvement (B - A): 13.00 percentage points
Relative improvement vs A: 26.00%
Two-proportion z statistic: 2.6223
Two-sided p-value: 0.008735
Significance threshold (alpha): 0.05
Statistical interpretation: Statistically significant difference at the 5% level.
Higher observed completion rate: Version B

Caution: Synthetic data demonstrates the analysis workflow only.
A statistically significant result does not establish causation or guarantee
that the same effect will occur with real visitors.
```

## 5. Interpretation
The absolute improvement is the difference between the two completion percentages, measured in **percentage points**. The relative improvement expresses that difference as a percentage of Version A's completion rate. These are different measures and should not be used interchangeably.

The z-test p-value indicates how unusual a difference at least this large would be under the test's equal-rate null hypothesis. A p-value below 0.05 is treated as statistically significant for this classroom exercise. Statistical significance does not prove that the form design caused the difference.

## 6. Limitations
- All records and outcomes are synthetic and do not represent actual users.
- The example uses fixed sample outcomes to demonstrate the workflow.
- The two-proportion z-test is an approximation and assumes independent observations and sufficiently large expected counts.
- The result should not be generalized to a real registration population.
- No user-level demographics, device information, or other explanatory variables are included.

## 7. Conclusion
In this synthetic example, Version B has the higher observed completion rate. The absolute and relative improvements, along with the statistical test result, are reported above. A real product decision would require a properly randomized live experiment, adequate sample-size planning, and monitoring for implementation issues.
