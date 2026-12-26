# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the valve-specific delta vector for that comparison case
4. Update all four tanks simultaneously with zero floor constraint

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors are specific to valve-comparison pairs and must be applied to all four tanks simultaneously.
- From **state-prediction-tk12-h15**: V3-HIGH applies delta [0, +1, -1, 0] to tanks [A, B, C, D].
- From **state-prediction-tk12-h20**: Confirms V3-HIGH delta [0, +1, -1, 0] with observed transitions.

## Execution Checklist
1. Identify valve V3 (connected to C and D)
2. Compare C (7) and D (3) → HIGH (left > right)
3. Apply delta vector [0, +1, -1, 0] to all tanks:
   - A: 2 + 0 = 2
   - B: 4 + 1 = 5
   - C: 7 - 1 = 6
   - D: 3 + 0 = 3
4. Clamp any negative values to zero (not needed here)
5. Verify all levels are non-negative and match expected delta application

## Cautions
- Only apply deltas for observed valve-comparison pairs (e.g., V3-HIGH is supported, but V3-EQUAL is not)
- Ensure simultaneous updates to all tanks without intermediate state checks
- Do not assume delta rules for untested cases (e.g., V3-EQUAL or V3-LOW)

Current observations and environment feedback always override this skill.