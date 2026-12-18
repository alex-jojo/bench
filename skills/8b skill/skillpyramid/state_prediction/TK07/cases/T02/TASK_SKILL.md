# Valve Operation State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V3) based on comparison cases and fixed delta rules.

## Possible Strategies
1. Identify the specified valve (V3) and its connected tanks (C and D).
2. Determine the comparison case between C and D (HIGH, EQUAL, or LOW).
3. Retrieve the delta vector for V3 when the comparison case is HIGH.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules (V3-HIGH):** The delta vector for V3 when C > D is [+1, -1, +1, 0]. This means:
  - Tank A increases by 1.
  - Tank B decreases by 1.
  - Tank C increases by 1.
  - Tank D remains unchanged.
- **Zero Clamping:** If any tank's level drops below zero after applying the delta, it is set to zero.

## Execution Checklist
1. **Identify Valve:** Confirm the specified valve is V3.
2. **Determine Comparison Case:** Compare C (8) and D (7). Since 8 > 7, the comparison case is HIGH.
3. **Retrieve Delta Vector:** Use the delta vector [+1, -1, +1, 0] for V3-HIGH.
4. **Apply Delta Vector:**
   - A: 5 + 1 = 6
   - B: 0 - 1 = -1 → Clamped to 0
   - C: 8 + 1 = 9
   - D: 7 + 0 = 7
5. **Verify Zero Clamping:** Ensure all values are non-negative.

## Cautions
- Assumes the delta vector for V3-HIGH is correctly [+1, -1, +1, 0].
- Ensures the comparison is strictly between the connected tanks (C and D).
- Applies the delta vector to all four tanks simultaneously, even if the valve connects only two.
- Clamps negative values to zero as specified.

Current observations and environment feedback always override this skill.