# Valve Action Prediction for V2-LOW

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening valve V2 when the comparison between B and C is LOW (B < C).

## Possible Strategies
1. Identify valve V2's connected tanks (B and C)
2. Confirm the LOW comparison state (B < C)
3. Apply the observed delta vector [0, 0, +1, -1] from state-prediction-tk12-h20 and state-prediction-tk12-h15
4. Apply changes to all tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk12-h20: When V2 is opened with B < C (LOW), the change vector is [0, 0, +1, -1]
- From state-prediction-tk12-h15: Confirmed V2-LOW applies [0, 0, +1, 0] to C but this was later refined in h20 to [0, 0, +1, -1]
- From state-prediction-tk12-h19: Verified V2-LOW consistently applies [0, 0, +1, -1] in multiple observations

## Execution Checklist
1. Confirm valve is V2 and comparison is LOW (B < C)
2. Apply delta vector [0, 0, +1, -1] to all tanks:
   - A: 5 + 0 = 5
   - B: 0 + 0 = 0
   - C: 10 + 1 = 11
   - D: 5 + (-1) = 4
3. Clamp any negative values (none needed in this case)
4. Return final state [5, 0, 11, 4]

## Cautions
- Only applicable when comparison is explicitly LOW (B < C)
- Delta vector [0, 0, +1, -1] is specific to V2-LOW case
- No evidence for EQUAL or HIGH cases for V2
- Ensure no tank levels fall below zero after applying deltas

Current observations and environment feedback always override this skill.