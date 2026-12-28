# Valve Delta Application Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify the valve** (V1: A-B, V2: B-C, V3: C-D) from the action input.
2. **Determine the comparison case** (LOW, EQUAL, HIGH) between the valve's assigned tanks.
3. **Retrieve the delta vector** for the valve and comparison case from verified rules.
4. **Apply the delta vector** to all four tanks simultaneously, clamping negative values to zero.
5. **Output the final tank levels** after applying the delta.

## Retrieved Lessons
- **Valve V3 (C-D):** When the comparison is **HIGH (C > D)**, the delta vector is `[0, 0, -1, 0]` (from `state-prediction-tk03-h15` and `state-prediction-tk03-h11`).
- **Consistency Check:** All delta vectors are applied simultaneously to all four tanks, even if only two are directly involved (as observed in `state-prediction-tk03-h11`).

## Execution Checklist
- **Step 1:** Confirm the valve is V3 (C-D).
- **Step 2:** Compare C (6) and D (3). Since 6 > 3, the comparison case is **HIGH**.
- **Step 3:** Retrieve delta vector for V3 and HIGH: `[0, 0, -1, 0]`.
- **Step 4:** Apply delta to all tanks:
  - A: 4 + 0 = 4
  - B: 9 + 0 = 9
  - C: 6 + (-1) = 5
  - D: 3 + 0 = 3
- **Step 5:** Clamp all values to ≥0 (no negatives here).

## Cautions
- Assumes consistent rule application across trajectories; may need adjustment if environment feedback contradicts expected deltas.
- Unverified rules for other comparison cases (e.g., V3 HIGH) may require further validation.
- Always prioritize the delta vector explicitly provided in the task context if conflicting rules exist.