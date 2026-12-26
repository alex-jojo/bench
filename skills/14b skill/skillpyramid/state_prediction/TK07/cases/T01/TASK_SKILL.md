# Valve Action Prediction for V2-High

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting tank levels [A, B, C, D] after opening valve V2 when B > C (HIGH comparison case).

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm HIGH comparison (B > C)
3. Apply delta vector [0, 0, -1, 0] from retrieved rules
4. Clamp negative values to zero

## Retrieved Lessons
- valve-action-rules-based-on-tank-comparison: Confirms V2 connects B and C
- state-prediction-tk07-h04: Defines V2-HIGH delta as [0, 0, -1, 0]
- state-prediction-tk07-h02: Confirms V2-HIGH delta as [0, 0, -1, 0]

## Execution Checklist
1. Verify initial state [A=6, B=4, C=1, D=5]
2. Confirm B (4) > C (1) = HIGH comparison
3. Apply delta vector [0, 0, -1, 0]
   - A: 6 + 0 = 6
   - B: 4 + 0 = 4
   - C: 1 + (-1) = 0
   - D: 5 + 0 = 5
4. Clamp values ≥0 (all already valid)

## Cautions
- Assumes delta [0, 0, -1, 0] is correct for V2-HIGH
- Does not account for untested valve behaviors
- Requires accurate comparison case identification

Current observations and environment feedback always override this skill.