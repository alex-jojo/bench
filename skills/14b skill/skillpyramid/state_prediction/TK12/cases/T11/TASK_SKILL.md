# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks
2. Compare the levels of connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector from rule tables for the valve-comparison pair
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors must be applied to all four tanks simultaneously, with explicit clamping to zero for negative values.
- From **state-prediction-tk12-h15**: V3-HIGH applies delta `[0, +1, -1, 0]` to tanks [A, B, C, D].
- From **state-prediction-tk12-h20**: Confirms V3-HIGH uses `[0, +1, -1, 0]` and validates the clamping behavior.

## Execution Checklist
1. Confirm valve is V3 (connected to tanks C and D)
2. Verify comparison is HIGH (C=9 > D=1)
3. Apply delta vector `[0, +1, -1, 0]` to all four tanks:
   - A: 5 + 0 = 5
   - B: 4 + 1 = 5
   - C: 9 - 1 = 8
   - D: 1 + 0 = 1
4. Ensure no tank levels are negative (all values are valid)
5. Return final levels [5, 5, 8, 1]

## Cautions
- Only applies to V3-HIGH case; other valves/comparison cases require different delta vectors
- Assumes rule tables are available and correctly defined for all valve-comparison pairs
- Does not handle unobserved cases (e.g., EQUAL or LOW for V3)
- Must explicitly clamp negative values to zero after applying deltas

Current observations and environment feedback always override this skill.