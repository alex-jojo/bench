# Valve Operation Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a specified valve (V1, V2, or V3) by applying predefined delta vectors based on the comparison of connected tanks. The delta vector is applied to all four tanks simultaneously with clamping to zero if negative.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the delta vector for the valve-comparison pair from the rule table.
4. Apply the delta vector to all four tanks simultaneously using the delta-vector-application skill.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V2 (B and C):** 
  - When **B = C** (EQUAL), the delta vector is `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).
  - This rule is derived from observed patterns in trajectory H09 and H15, where V2 in EQUAL cases consistently followed this delta.

## Execution Checklist
1. **Identify Valve:** Confirm the valve is V2.
2. **Determine Comparison Case:** 
   - Compare B (7) and C (7) → EQUAL.
3. **Retrieve Delta Vector:** 
   - For V2 and EQUAL, delta vector is `[0, -1, 0, +1]`.
4. **Apply Delta Vector:**
   - A: 6 + 0 = 6
   - B: 7 + (-1) = 6
   - C: 7 + 0 = 7
   - D: 6 + 1 = 7
5. **Clamp Values:** All values are non-negative, so no clamping needed.

## Cautions
- Ensure the delta vector is correctly applied to all four tanks simultaneously.
- Verify the comparison case is accurately determined from the original state.
- No partial updates; all deltas are applied at once.

Current observations and environment feedback always override this skill.