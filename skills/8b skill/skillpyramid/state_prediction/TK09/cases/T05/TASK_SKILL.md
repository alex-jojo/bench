# Valve Level Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, and D after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C).
2. Compare the levels of B and C to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for V2 in the HIGH comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V2 (B-C) HIGH comparison**: Delta vector `[0, +1, -1, +1]` (from state-prediction-tk09-h13). This rule increases B, decreases C, and increases D.
- **Clamping rule**: Ensure all tank levels are non-negative after applying deltas.
- **Fixed deltas**: The delta vector is fixed per valve-comparison pair and cannot be modified.

## Execution Checklist
1. **Confirm Valve Identity**: The specified valve is V2, which connects tanks B and C.
2. **Determine Comparison Case**: Compare B (8) and C (0). Since B > C, the comparison case is HIGH.
3. **Retrieve Delta Vector**: For V2 in HIGH case, use `[0, +1, -1, +1]`.
4. **Apply Delta Vector**:
   - A: `8 + 0 = 8`
   - B: `8 + 1 = 9`
   - C: `0 - 1 = -1 → 0` (clamped)
   - D: `9 + 1 = 10`
5. **Return Updated Levels**: `[8, 9, 0, 10]`

## Cautions
- **Inconsistent Data**: Some retrieved skills show conflicting delta vectors for V2's HIGH case. Prioritize the delta vector explicitly validated in state-prediction-tk09-h13.
- **Clamping Rule**: Always ensure tank levels are non-negative after applying deltas.
- **Fixed Deltas**: Use only the delta vector defined for the specified valve and comparison case.

Current observations and environment feedback always override this skill.