# Valve State Prediction (TK03)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, using comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the activated valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve V1 (A-B) LOW**: Delta = [0, +1, 0, -1] (from `valve-delta-vector-application` and `state-prediction-tk03-h19`)
- **Comparison Case Logic**: For V1, compare A and B. Use LOW when A < B.
- **Delta Application**: All tanks are updated simultaneously with the same delta vector, even if not directly connected.

## Execution Checklist
1. **Confirm Valve**: Identified as V1.
2. **Compare Tanks**: A=4, B=10 → A < B → LOW.
3. **Apply Delta**: [0, +1, 0, -1].
4. **Calculate New Levels**:
   - A: 4 + 0 = 4
   - B: 10 + 1 = 11
   - C: 1 + 0 = 1
   - D: 4 - 1 = 3
5. **Clamp Values**: All values ≥ 0, no changes needed.

## Cautions
- Assumes delta vectors are correctly defined for the specified valve and comparison case.
- Ensures simultaneous updates to all tanks, even if not directly connected.
- No additional constraints beyond the provided rules.

Current observations and environment feedback always override this skill.