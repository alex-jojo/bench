# Valve Action Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening valve V3 based on the comparison case (HIGH, EQUAL, LOW) between tanks C and D.

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D)
2. Compare C and D levels to determine the case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for V3 in the identified case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to 0

## Retrieved Lessons
- From state-prediction-tk10-h01: V3 HIGH applies delta [0, +1, -1, 0] when C > D
- From state-prediction-tk10-h06: Confirmed V3 HIGH delta [0, +1, -1, 0] in multiple observations
- From state-prediction-tk10-h14: V3 HIGH (C > D) applies [0, +1, -1, 0]

## Execution Checklist
1. Confirm valve is V3 (assigned to C and D)
2. Verify comparison case is HIGH (C > D)
3. Apply delta [0, +1, -1, 0] to all tanks:
   - A: 7 + 0 = 7
   - B: 3 + 1 = 4
   - C: 7 - 1 = 6
   - D: 5 + 0 = 5
4. Clamp any negative values to 0 (not needed here)
5. Return final levels [7, 4, 6, 5]

## Cautions
- Only applies to V3's HIGH case (C > D)
- Delta rules are specific to the comparison case
- Assumes no concurrent valve actions
- Requires accurate delta table for V3

Current observations and environment feedback always override this skill.