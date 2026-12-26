# Valve Action Prediction for V3 LOW Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening valve V3 when the comparison between its assigned tanks (C and D) is LOW (C < D).

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D)
2. Confirm the LOW comparison case (C < D)
3. Apply the predefined delta vector for V3 LOW case
4. Clamp all tank levels to ≥0 after applying changes

## Retrieved Lessons
- From state-prediction-tk06-h08: V3 LOW case shows pattern [0, +1, 0, -1] (B↑1, D↓1)
- From state-prediction-tk06-h15: V3 LOW case shows [0, +1, 0, -1] (B↑1, D↓1)
- From state-prediction-tk06-h05: V3 LOW case shows [0, +1, 0, -1] (B↑1, D↓1)

## Execution Checklist
1. Verify valve assignment: V3 connects tanks C and D
2. Confirm comparison case: C (2) < D (3) → LOW
3. Apply delta vector [0, +1, 0, -1] to all tanks:
   - A: 8 + 0 = 8
   - B: 7 + 1 = 8
   - C: 2 + 0 = 2
   - D: 3 - 1 = 2
4. Clamp values: All results ≥0, no changes needed

## Cautions
- Assumes delta vector [0, +1, 0, -1] is correct for V3 LOW case
- Does not account for potential rule variations in EQUAL cases
- Requires accurate initial state observation

Current observations and environment feedback always override this skill.