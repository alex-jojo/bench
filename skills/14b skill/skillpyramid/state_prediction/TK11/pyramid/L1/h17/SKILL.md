---
name: state-prediction-tk11-h17
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (with delta application reuse)
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply valve-specific water level changes based on tank comparison cases (HIGH/LOW/EQUAL) using a reusable delta application mechanism.

## When to Use
When a valve action (V1, V2, or V3) is executed and its connected tanks have a known comparison case (e.g., V1 for A-B, V2 for B-C, V3 for C-D).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vector for the valve-case combination (from observed rules)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the valve-case-specific delta vector from observed rules
4. [reuse skill: valve-comparison-delta-application | when: delta vector applied | provides: updated water levels]
5. Verify results match expected behavior for the valve-case combination

## Verification
- Confirm the delta vector matches the valve-case combination from observed rules
- Ensure all tank levels are nonnegative after application
- Verify the change aligns with the valve's documented behavior

## Constraints / Guardrails
- Requires predefined delta vectors for the specific valve-case combinations
- Does not handle unobserved or conflicting cases
- Assumes comparison cases are already determined
- Unresolved cases remain untested and may produce unexpected results

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping

## Observed Rules
- **V1 (A-B):**
  - **LOW (A < B):** [1, -1, 0, 1]
  - **EQUAL (A = B):** [-1, 1, 0, 0]
- **V2 (B-C):**
  - **HIGH (B > C):** [0, 0, 0, -1]
- **V3 (C-D):**
  - **LOW (C < D):** [0, 1, 0, 0]

## Unresolved Cases
- **V1:** Effects for HIGH (A > B) and other scenarios (e.g., C, D changes) are untested.
- **V2:** Effects for EQUAL (B = C) or LOW (B < C) are untested.
- **V3:** Effects for EQUAL (C = D) or HIGH (C > D) are untested.
