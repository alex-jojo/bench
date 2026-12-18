# Predict Valve Impact on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the valve** (V2 in this case) and its connected tanks (B and C).
2. **Determine the comparison case** by comparing the levels of B and C. Since B (3) < C (5), the comparison case is LOW.
3. **Retrieve the delta vector** for V2 and LOW case from the rule table. Based on the retrieved skill `state-prediction-tk09-h09`, the delta vector is `[0, -1, +1, 0]`.
4. **Apply the delta vector** to all four tanks simultaneously:
   - A: 1 + 0 = 1
   - B: 3 - 1 = 2
   - C: 5 + 1 = 6
   - D: 8 + 0 = 8
5. **Clamp negative values** to zero (not needed in this case).

## Retrieved Lessons
- **Valve Delta Rules**: For V2 (B-C) with LOW comparison (B < C), the delta vector is `[0, -1, +1, 0]` (from `state-prediction-tk09-h09`).
- **Consistency Check**: The delta vector applies to all four tanks simultaneously, even though only B and C are directly connected to V2.

## Execution Checklist
- **Valve Identification**: Confirm the action is V2 (connected to B and C).
- **Comparison Case**: Verify B (3) < C (5) → LOW.
- **Delta Vector**: Use `[0, -1, +1, 0]` for V2 LOW.
- **Apply Deltas**: Calculate new levels as [1, 2, 6, 8].
- **Clamping**: Ensure no tank level is negative (already satisfied).

## Cautions
- **Rule Consistency**: Ensure the delta vector matches the expected change for the valve-comparison pair.
- **Clamping Rule**: Negative values must be set to 0.
- **No Extrapolation**: Only use deltas defined in retrieved skills for tested cases.

Current observations and environment feedback always override this skill.