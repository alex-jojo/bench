# Predict Water Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on the specified comparison case and predefined delta vectors.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) specified in the action.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) based on the initial tank levels.
3. **Retrieve the delta vector** for the valve and comparison case from the provided rules.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values** to zero after applying the delta.

## Retrieved Lessons
- **V1 (A/B) HIGH**: Delta vector `[-1, 0, -1, +1]` (from state-prediction-tk02-h03 and state-prediction-tk02-h13).
- **Comparison logic**: HIGH is determined by comparing the left tank (A for V1, B for V2, C for V3) to the right tank (B for V1, C for V2, D for V3).
- **Clamping rules**: All resulting levels are set to zero if negative.

## Execution Checklist
1. **Identify the valve** (V1 in this case).
2. **Compare the assigned tanks** (A and B for V1): A = 9, B = 4 → HIGH (A > B).
3. **Apply the delta vector** for V1 HIGH: `[-1, 0, -1, +1]`.
4. **Update each tank**:
   - A: 9 - 1 = 8
   - B: 4 + 0 = 4
   - C: 0 - 1 = -1 → 0 (clamped)
   - D: 0 + 1 = 1
5. **Output the final state**: [8, 4, 0, 1].

## Cautions
- Ensure the comparison case is correctly evaluated (HIGH/EQUAL/LOW) based on the initial tank levels.
- Verify that the delta vector matches the valve and comparison case as defined in the retrieved skills.
- Clamp all negative values to zero after applying the delta vector.
- This skill assumes the provided delta vectors are accurate and consistent with the benchmark rules.