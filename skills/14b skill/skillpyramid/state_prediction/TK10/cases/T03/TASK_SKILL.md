# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes after opening a valve based on tank comparisons (HIGH, EQUAL, LOW)

## Possible Strategies
1. Identify valve and its assigned tank pair (V2 = B-C)
2. Compare assigned tanks to determine case (EQUAL)
3. Retrieve delta vector for V2-EQUAL case
4. Apply delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From valve-comparison-delta-framework: Structured approach to applying delta vectors based on comparison cases
- From state-prediction-tk10-h08: V2 EQUAL case applies delta [0, -1, 0, +1]
- From state-prediction-tk10-h01: Confirmed V2 EQUAL case behavior with B-C comparison

## Execution Checklist
1. Confirm valve assignment: V2 affects tanks B and C
2. Verify comparison case: B = C (7 = 7) confirms EQUAL case
3. Apply delta vector [0, -1, 0, +1] to all tanks:
   - A: 6 + 0 = 6
   - B: 7 + (-1) = 6
   - C: 7 + 0 = 7
   - D: 6 + 1 = 7
4. Clamp any negative values (none needed here)
5. Return final state [6, 6, 7, 7]

## Cautions
- Requires explicit delta rules for each valve-comparison case
- Must apply changes atomically to all tanks
- Unobserved cases (e.g., V2 HIGH) require additional data
- Negative values must be clamped to zero

Current observations and environment feedback always override this skill.