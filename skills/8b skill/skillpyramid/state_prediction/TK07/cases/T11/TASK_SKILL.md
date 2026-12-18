# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case.

## Possible Strategies
1. Identify the specified valve (V1/V2/V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V1 (A-B):** For LOW comparison (A < B), the delta vector is [0, -1, 0, 0] (B decreases by 1).
- **Delta Application:** All changes are applied simultaneously to all four tanks.
- **Zeroing:** If any tank’s level drops below zero after applying the delta, it is set to zero.

## Execution Checklist
1. **Validate Valve Specification:** Confirm the valve is V1, V2, or V3.
2. **Determine Comparison Case:** 
   - For V1 (A-B): Compare A (5) and B (8). Since 5 < 8, the comparison case is LOW.
3. **Retrieve Delta Vector:** 
   - For V1 LOW, use delta = [0, -1, 0, 0].
4. **Apply Delta Vector:** 
   - A: 5 + 0 = 5
   - B: 8 + (-1) = 7
   - C: 9 + 0 = 9
   - D: 2 + 0 = 2
5. **Enforce Non-Negative Levels:** All values are non-negative, so no clamping is needed.

## Cautions
- Assumes the delta vector for V1 LOW is [0, -1, 0, 0] based on retrieved skills.
- No evidence supports EQUAL comparisons for any valve; avoid using unresolved cases.
- Ensure the comparison case is correctly identified before applying the delta vector.

Current observations and environment feedback always override this skill.