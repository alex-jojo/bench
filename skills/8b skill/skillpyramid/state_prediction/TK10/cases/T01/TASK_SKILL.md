# Valve Delta Rules and Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a specified valve (V1, V2, or V3) by applying predefined delta vectors based on the comparison case of connected tanks. All four tanks are updated simultaneously with clamping to zero if negative.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve-comparison pair from the rule table:
   - **V3 (C and D):**
     - **LOW (C < D):** `[0, 0, 0, -1]` (D decreases by 1)
4. Apply the delta vector to all four tanks simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve V3 (C and D):** For LOW comparison (C < D), the delta vector is `[0, 0, 0, -1]` (D decreases by 1).
- **Delta Vector Application:** All four tanks are updated simultaneously, and negative values are clamped to zero.

## Execution Checklist
- **Identify Valve:** Confirm the valve is V3.
- **Determine Comparison Case:** Compare C and D. Since C=4 < D=7, the comparison case is LOW.
- **Retrieve Delta Vector:** Use `[0, 0, 0, -1]` for V3 LOW.
- **Apply Delta Vector:**
  - A: `4 + 0 = 4`
  - B: `6 + 0 = 6`
  - C: `4 + 0 = 4`
  - D: `7 + (-1) = 6`
- **Clamp Values:** All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the comparison case is correctly determined before applying the delta vector.
- Verify that all four tanks are updated simultaneously with the delta vector.
- Clamp negative values to zero if any occur during the update.