# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta vectors for comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve V1 (A-B):** 
  - **EQUAL (A = B):** Delta = [0, 0, 0, 0] (no change)
  - **LOW (A < B):** Delta = [0, +1, 0, -1]
  - **HIGH (A > B):** Delta = [0, 0, 0, 0] (default no change)
- **Valve V2 (B-C):** 
  - **LOW (B < C):** Delta = [-1, -1, +1, 0]
  - **EQUAL (B = C):** Delta = [-1, 0, -1, 0]
  - **HIGH (B > C):** Delta = [0, 0, 0, +1]
- **Valve V3 (C-D):** 
  - **LOW (C < D):** Delta = [-1, +1, +1, 0]
  - **EQUAL (C = D):** Delta = [-1, 0, -1, 0]
  - **HIGH (C > D):** Delta = [0, 0, 0, 0] (default no change)

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V1.
2. **Determine Comparison Case**: 
   - Compare A and B (1 vs 1) → EQUAL.
3. **Retrieve Delta Vector**: 
   - For V1 EQUAL → [0, 0, 0, 0].
4. **Apply Delta Vector**: 
   - A: max(0, 1 + 0) = 1
   - B: max(0, 1 + 0) = 1
   - C: max(0, 5 + 0) = 5
   - D: max(0, 9 + 0) = 9

## Cautions
- Assumes delta vectors are correctly defined for all comparison cases.
- Requires proper zero-clamping after all updates.
- Defaults to no change for unresolved comparison cases (e.g., V1 HIGH).
Current observations and environment feedback always override this skill.