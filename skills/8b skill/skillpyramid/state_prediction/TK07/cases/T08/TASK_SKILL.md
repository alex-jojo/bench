# Valve State Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks after opening a specified valve, applying delta rules based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, or LOW).
3. Retrieve the predefined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve V3 (C-D):** For LOW comparison (C < D), the delta vector is [0, -1, 0, 0] (based on observed patterns for similar cases).
- **Simultaneous Updates:** All four tanks are updated with the delta vector in [A, B, C, D] order.
- **Zero Clamping:** If any tank's level drops below zero after applying the delta, it is set to zero.

## Execution Checklist
1. **Identify Valve:** Confirm the specified valve is V3.
2. **Determine Comparison Case:** Compare C (8) and D (9). Since C < D, the comparison case is LOW.
3. **Retrieve Delta Vector:** For V3's LOW case, the delta vector is [0, -1, 0, 0].
4. **Apply Delta:** 
   - A: 6 + 0 = 6
   - B: 5 + (-1) = 4
   - C: 8 + 0 = 8
   - D: 9 + 0 = 9
5. **Clamp Values:** All values are non-negative, so no clamping is needed.

## Cautions
- The delta vector for V3's LOW case is inferred based on observed patterns, as it is not explicitly documented in all retrieved skills.
- Ensure the comparison case strictly uses the connected tanks for the specified valve (C and D for V3).
- Verify that the delta vector is applied to all four tanks simultaneously.

Current observations and environment feedback always override this skill.