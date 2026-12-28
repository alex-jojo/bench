# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on pre-defined rules for comparison cases and valve-specific delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D).
2. **Determine Comparison Case**: Evaluate the relationship between the assigned tanks (EQUAL, HIGH, LOW).
3. **Apply Delta Vector**: Use retrieved rules to retrieve the delta vector for the valve and comparison case.
4. **Update Tanks**: Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve V1 (A/B) - LOW (A < B)**: Delta vector `[+1, -1, 0, +1]` (from state-prediction-tk11-h07).
- **Valve V1 (A/B) - EQUAL (A = B)**: Delta vector `[-1, +1, 0, 0]` (from state-prediction-tk11-h03).
- **Valve V2 (B/C) - HIGH (B > C)**: Delta vector `[0, 0, -1, -1]` (from state-prediction-tk11-h07).
- **Valve V3 (C/D) - LOW (C < D)**: Delta vector `[0, 0, 0, 0]` (from state-prediction-tk11-h09).

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V1 in this case).
2. **Compare Assigned Tanks**: For V1, compare A (2) and B (5). Since 2 < 5, the comparison case is **LOW**.
3. **Retrieve Delta Vector**: Use the delta vector for V1 and LOW: `[+1, -1, 0, +1]`.
4. **Apply Delta Vector**:
   - A: 2 + 1 = 3
   - B: 5 - 1 = 4
   - C: 9 + 0 = 9
   - D: 3 + 1 = 4
5. **Clamp Negative Values**: All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the comparison case is calculated using the original before state, not the modified state.
- Verify that delta vectors are applied simultaneously to all tanks.
- If the delta vector includes changes to unassigned tanks (e.g., D for V1), ensure consistency with the problem's valve assignment rules.