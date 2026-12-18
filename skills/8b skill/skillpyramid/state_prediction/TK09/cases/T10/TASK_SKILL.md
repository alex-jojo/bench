# Valve Delta Prediction Based on Comparison Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the water levels in all four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. Confirm the valve identity (V1, V2, or V3) and its connected tanks
2. Compare the connected tanks to determine the comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector for the specified valve and comparison_case from established rules
4. Apply the delta vector to all four tanks simultaneously with zero-clamping

## Retrieved Lessons
- **Valve V1 (A-B):** For LOW comparison (B > A), the delta vector is [0, -1, 0, 0] (B decreases by 1)
- **Valve V2 (B-C):** For LOW comparison (C > B), delta vector is [0, -1, +1, 0]
- **Valve V3 (C-D):** For LOW comparison (D > C), delta vector is [0, 0, 0, +1]
- Deltas are applied to all four tanks simultaneously, even if the valve only connects two tanks
- Negative values after applying deltas are clamped to 0

## Execution Checklist
1. **Identify Valve:** Confirm action is V1 (A-B)
2. **Check Comparison:** Before state [3, 6, 2, 3] shows B (6) > A (3) → LOW
3. **Apply Delta:** Use [0, -1, 0, 0] vector
4. **Calculate New Levels:**
   - A: max(0, 3 + 0) = 3
   - B: max(0, 6 + (-1)) = 5
   - C: max(0, 2 + 0) = 2
   - D: max(0, 3 + 0) = 3
5. **Return Result:** [3, 5, 2, 3]

## Cautions
- Assumes delta rules are available for specified valve and comparison_case
- Requires correct initial comparison evaluation
- No extrapolation beyond defined rules
- Clamping to zero is applied to all tanks

Current observations and environment feedback always override this skill.