# Valve Operation Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and comparison case (HIGH, LOW, EQUAL)
2. Retrieve the fixed delta vector from the valve-delta-rules skill based on the valve and comparison case
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any negative values to zero

## Retrieved Lessons
- **Valve Delta Rules**: For V1 (A-B) with LOW comparison (A < B), the delta vector is [1, -1, 0, 1] (A↑1, B↓1, D↑1)
- **Delta Application**: All four tanks must be updated simultaneously with the delta vector
- **Clamping**: Ensure no tank level falls below zero using `max(0, before[i] + delta[i])`

## Execution Checklist
1. **Identify Valve**: Confirm action is V1 (A-B)
2. **Determine Comparison Case**: Since comparison is LOW (A < B), use V1 LOW delta
3. **Apply Delta Vector**: 
   - A: 2 + 1 = 3
   - B: 5 - 1 = 4
   - C: 9 + 0 = 9
   - D: 3 + 1 = 4
4. **Clamp Values**: All values are non-negative, no changes needed

## Cautions
- Only V1 is active; V2 and V3 remain unchanged
- Delta vector is fixed for V1 LOW case
- No negative values to clamp in this scenario

Current observations and environment feedback always override this skill.