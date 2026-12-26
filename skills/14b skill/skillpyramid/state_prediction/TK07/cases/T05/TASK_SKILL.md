# Valve Action Prediction for V2-High Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting tank levels [A, B, C, D] after opening valve V2 when the comparison case is HIGH (B > C).

## Possible Strategies
1. Identify valve V2 and its connected tanks B and C
2. Confirm the HIGH comparison case (B > C)
3. Retrieve the delta vector for V2-HIGH from lower-level skills
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From `state-prediction-tk07-h04`: When V2 is opened with B > C (HIGH), the delta vector is [0, 0, -1, 0] (C decreases by 1)
- From `state-prediction-tk07-h02`: Confirms V2-HIGH behavior with delta [0, 0, -1, 0]
- From `valve-action-rules-based-on-tank-comparison`: Delta vectors must be applied to all four tanks simultaneously

## Execution Checklist
1. Verify the initial state [A, B, C, D] = [6, 8, 7, 2]
2. Confirm valve V2 is opened and comparison case is HIGH (B=8 > C=7)
3. Apply delta vector [0, 0, -1, 0] to all tanks:
   - A: 6 + 0 = 6
   - B: 8 + 0 = 8
   - C: 7 - 1 = 6
   - D: 2 + 0 = 2
4. Clamp any negative values to zero (not needed here)
5. Return final state [6, 8, 6, 2]

## Cautions
- Only applies when the comparison case is explicitly HIGH (B > C)
- Delta vector [0, 0, -1, 0] is specific to V2-HIGH case
- Negative tank levels are clamped to zero after applying changes
- Requires access to lower-level skills defining valve-specific delta rules

Current observations and environment feedback always override this skill.